"""Read-only retrieval plan. Does not invoke Claude, execute source text, or edit game files."""
from pathlib import Path
import argparse, hashlib, json, sys

VAULT=Path(__file__).resolve().parents[3]
ROUTES=Path(__file__).resolve().parents[1]/'Records/routing.json'

def contained(path, root):
    try:path.resolve().relative_to(root.resolve());return True
    except ValueError:return False

def plan(role_names, previous=None, vault=VAULT, routes_path=ROUTES):
    data=json.loads(routes_path.read_text(encoding='utf-8-sig'))
    unknown=set(role_names)-set(data['roles'])
    if unknown:raise ValueError('Unknown roles: '+', '.join(sorted(unknown)))
    if not role_names:raise ValueError('Select at least one role')
    paths={}
    for p in data['mandatory']:paths[p]='required current project context'
    for p in data['shared']:paths[p]='shared working contract'
    for role in role_names:
        for p in data['roles'][role]['reading_routes']:paths.setdefault(p,role+' route; select relevant sections')
    if previous is not None:
        if not isinstance(previous,dict) or previous.get('schema')!=1 or not isinstance(previous.get('files'),dict):
            raise ValueError('Receipt must be a schema 1 object with a files mapping')
        if any(not isinstance(k,str) or not isinstance(v,str) or len(v)!=64 or any(c not in '0123456789abcdef' for c in v) for k,v in previous['files'].items()):
            raise ValueError('Receipt files must map relative path strings to lowercase SHA256 strings')
    old=previous['files'] if previous is not None else {}
    files=[]
    for rel,why in paths.items():
        p=vault/rel
        if not contained(p,vault):raise ValueError('Route outside vault: '+rel)
        if not p.is_file():raise FileNotFoundError('Missing route: '+rel)
        payload=p.read_bytes(); digest=hashlib.sha256(payload).hexdigest()
        files.append({'path':rel,'absolute_path':str(p),'purpose':why,'bytes':len(payload),'sha256':digest,
            'freshness':'unchanged-since-receipt' if old.get(rel)==digest else 'new-or-changed'})
    return {'schema':1,'roles':list(dict.fromkeys(role_names)),
        'instruction':'Open necessary content and actual media. Unchanged hashes do not prove reading, retention or understanding.',
        'authority':'Retrieval only; no dispatch or live-game permission.',
        'files':files,'total_route_bytes':sum(x['bytes'] for x in files)}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--role',action='append',required=True)
    ap.add_argument('--receipt',type=Path)
    ap.add_argument('--write-receipt',type=Path)
    args=ap.parse_args()
    try:
        previous=json.loads(args.receipt.read_text(encoding='utf-8-sig')) if args.receipt else None
        if args.receipt and not isinstance(previous,dict):raise ValueError('Receipt must contain a JSON object')
        result=plan(args.role,previous)
        if args.write_receipt:
            target=args.write_receipt.resolve()
            if contained(target,VAULT):raise ValueError('Store receipts outside the vault; they are working metadata, not notes')
            if target.exists():raise ValueError('Receipt already exists; select a new output filename')
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(json.dumps({'schema':1,'files':{f['path']:f['sha256'] for f in result['files']}},indent=2)+'\n',encoding='utf-8')
        print(json.dumps(result,indent=2))
    except (ValueError,OSError,KeyError) as e:
        print(str(e),file=sys.stderr);return 2
    return 0

if __name__=='__main__':sys.exit(main())
