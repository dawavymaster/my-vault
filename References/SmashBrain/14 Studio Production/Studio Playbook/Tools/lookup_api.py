"""Find exact documented API symbols without loading reference archives into model context.
Read-only lookup; --build writes only this utility's derived local index.
"""
from pathlib import Path
import argparse,hashlib,json,re,sys

VAULT=Path(__file__).resolve().parents[3]
BASE=VAULT/'90 Research Archive/Campaigns/Studio Capability Expansion 2026-10-17'
INDEX=Path(__file__).resolve().parents[1]/'Records/api-lookup.json'

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def build():
    records=[];sources=[]
    for label in ['Blender Members','Blender Operators','Roblox Symbols']:
        source=BASE/label/'Records/manifest.json'
        data=json.loads(source.read_text(encoding='utf-8-sig'))
        sources.append({'path':source.relative_to(VAULT).as_posix(),'sha256':digest(source)})
        if label=='Blender Members':
            for r in data['records']:
                records.append({'symbol':f"bpy.types.{r['owner']}.{r['identifier']}",'kind':r['kind'],'engine':'blender','version':data['source_version'],'path':(BASE/label/r['path']).relative_to(VAULT).as_posix(),'sha256':r['output_sha256']})
        elif label=='Blender Operators':
            for r in data['operators']:
                records.append({'symbol':r['callname'],'kind':'operator','engine':'blender','version':data['blender_version'],'path':(BASE/label/r['path']).relative_to(VAULT).as_posix(),'sha256':r['sha256']})
        else:
            for r in data['files']:
                records.append({'symbol':r['qualified_symbol'],'kind':r['kind'],'engine':'roblox','version':data['commit'],'path':r['note'],'sha256':r['note_sha256']})
    identities={(r['engine'],r['kind'],r['symbol']) for r in records}
    if len(identities)!=len(records):raise ValueError('Duplicate kind-qualified symbol identity')
    for r in records:
        p=(VAULT/r['path']).resolve()
        if not p.is_relative_to(VAULT) or not p.is_file():raise ValueError('Invalid reference path: '+r['path'])
    INDEX.write_text(json.dumps({'schema':1,'sources':sources,'records':records},separators=(',',':'))+'\n',encoding='utf-8')
    return {'status':'built','documented_symbols':len(records),'index':str(INDEX),'behavior':'No API example or operator executed'}

def select(records,query,engine=None,limit=8):
    if not query.strip():raise ValueError('Query must not be empty')
    if not 1<=limit<=25:raise ValueError('Limit must be between 1 and 25')
    pool=[r for r in records if engine is None or r['engine']==engine]
    exact=[r for r in pool if r['symbol']==query]
    if exact:return {'match':'exact-case','total_matches':len(exact),'results':exact[:limit]}
    normalized=[r for r in pool if r['symbol'].replace(':','.')==query.replace(':','.')]
    if normalized:return {'match':'normalized-separator','total_matches':len(normalized),'results':normalized[:limit]}
    exact_fold=[r for r in pool if r['symbol'].replace(':','.').casefold()==query.replace(':','.').casefold()]
    if exact_fold:return {'match':'case-insensitive-ambiguous' if len(exact_fold)>1 else 'case-insensitive','total_matches':len(exact_fold),'results':exact_fold[:limit]}
    words=re.findall(r'\w+',query.casefold())
    matches=[r for r in pool if all(w in r['symbol'].casefold() for w in words)] if words else []
    matches.sort(key=lambda r:(len(r['symbol']),r['symbol'],r['kind']))
    return {'match':'search' if matches else 'not-in-eligible-index','total_matches':len(matches),'results':matches[:limit]}

def lookup(query,engine=None,limit=8):
    data=json.loads(INDEX.read_text(encoding='utf-8'))
    for r in data['sources']:
        if digest(VAULT/r['path'])!=r['sha256']:raise ValueError('Lookup index is stale; rebuild after reviewing changed source manifests')
    result=select(data['records'],query,engine,limit)
    for r in result['results']:
        if digest(VAULT/r['path'])!=r['sha256']:raise ValueError('Referenced card changed after its manifest: '+r['path'])
        r['absolute_path']=str(VAULT/r['path'])
    result['evidence']='Imported reference, not tested behavior. Read the card, current rules, owning type and required context.'
    result['coverage']='Only eligible documented symbols in three pinned libraries; no match does not prove API absence.'
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--build',action='store_true');ap.add_argument('--query')
    ap.add_argument('--engine',choices=['blender','roblox']);ap.add_argument('--limit',type=int,default=8)
    args=ap.parse_args()
    try:
        if args.build:
            if args.query:raise ValueError('Build and lookup are separate operations')
            output=build()
        elif args.query is not None:output=lookup(args.query,args.engine,args.limit)
        else:raise ValueError('Supply --query or --build')
        print(json.dumps(output,indent=2));return 0
    except (ValueError,OSError,KeyError) as e:print(str(e),file=sys.stderr);return 2

if __name__=='__main__':sys.exit(main())
