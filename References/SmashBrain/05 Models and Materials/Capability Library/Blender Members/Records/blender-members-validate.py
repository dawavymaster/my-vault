"""Independent parsing checks for generated symbol cards; no Blender execution.
SPDX-License-Identifier: GPL-3.0-or-later
"""
from pathlib import Path
from collections import Counter, defaultdict, deque
from datetime import datetime, timezone
from urllib.parse import unquote, urlparse
import hashlib, html, json, re, shutil

V=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain')
D=V/'05 Models and Materials/Capability Library/Blender Members'
O=Path('C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/outputs/StudioPlaybook')
M=json.loads((D/'Records/manifest.json').read_text(encoding='utf-8'))
if not (D/'Records/validation.json').exists():
    (D/'Records/validation.json').write_text('{"status":"validation-in-progress"}\n',encoding='utf-8')
SNAP=Path(M['source_snapshot']);RAW=json.loads(SNAP.read_text(encoding='utf-8'))
OLD=SNAP.parent.parent
DECL=json.loads((OLD/'Records/type-source-declarations.json').read_text(encoding='utf-8'))
errors=[];warnings=[];counts=Counter();graph=defaultdict(list);link_targets={};all_text={}

def digest(b):return hashlib.sha256(b).hexdigest()
def canon(m):return json.dumps(m,ensure_ascii=False,separators=(',',':'))
def issue(symbol,kind,detail):errors.append({'symbol':symbol,'kind':kind,'detail':detail})
def unesc(s):
    s=s.replace('<br>','\n')
    s=re.sub(r'\\([\\`*_\[\]])',r'\1',s)
    return html.unescape(s)
def section(s,heading):
    marker='## '+heading+'\n\n'
    if marker not in s:return ''
    v=s.split(marker,1)[1]
    return re.split(r'^## ',v,maxsplit=1,flags=re.M)[0]
def quote_description(s):
    return '\n'.join(unesc(l[2:]) for l in s.splitlines() if l.startswith('> '))
def fields(s):
    out={}
    for k,val in re.findall(r'^- `([^`]+)`: `(.*)`$',s,re.M):
        out[k]=json.loads(val)
        if '`' in val:warnings.append({'kind':'inline-backtick-value','field':k,'value':val})
    return out
def enum_values(s):
    if 'Static enum items recorded in this process:' not in s:return None
    block=s.split('Static enum items recorded in this process:\n\n',1)[1]
    rows=[]
    for l in block.splitlines()[2:]:
        if not l.startswith('| '):break
        vals=[unesc(v) for v in l[2:-2].split(' | ')]
        if len(vals)!=4:raise ValueError(f'enum cell count {len(vals)}')
        rows.append({'identifier':vals[0],'name':vals[1],'description':vals[2],'value':int(vals[3])})
    return rows
def check_record(symbol,src,rendered,omit):
    expected={k:v for k,v in src.items() if k not in omit}
    actual=fields(rendered)
    if expected!=actual:
        issue(symbol,'metadata mismatch',{'expected':expected,'actual':actual})
    counts['metadata_fields_compared']+=len(expected)
    if 'enum_items_static' in src:
        actual=enum_values(rendered)
        if actual!=src['enum_items_static']:issue(symbol,'static enum mismatch',{'expected':src['enum_items_static'],'actual':actual})
        counts['static_enum_items_compared']+=len(src['enum_items_static'])

records=M['records'];keys=[r['symbol_key'] for r in records]
if len(keys)!=len(set(keys)):issue('archive','duplicate symbols',True)
paths=[r['path'].lower() for r in records]
if len(paths)!=len(set(paths)):issue('archive','case-insensitive path collision',True)
expected=set()
for owner,t in RAW['types'].items():
    for kind,field in [('property','own_properties'),('function','own_functions')]:
        for m in t[field]:
            d=m.get('description','').strip()
            if d and d.lower() not in {m['identifier'].replace('_',' ').lower(),m.get('name','').strip().lower()}:
                expected.add(f'{owner}:{kind}:{m["identifier"]}')
if expected!=set(keys):issue('archive','eligibility mismatch',{'missing':sorted(expected-set(keys)),'extra':sorted(set(keys)-expected)})
if digest(SNAP.read_bytes())!=M['source_snapshot_sha256']:issue('archive','snapshot hash changed',True)

for r in records:
    p=D/r['path'];s=p.read_text(encoding='utf-8');all_text[p.resolve()]=s
    owner,kind,ident=r['owner'],r['kind'],r['identifier'];key=r['symbol_key']
    field='own_properties' if kind=='property' else 'own_functions'
    matches=[m for m in RAW['types'][owner][field] if m['identifier']==ident]
    if len(matches)!=1:issue(key,'source lookup not unique',len(matches));continue
    src=matches[0]
    if digest(canon(src).encode())!=r['source_record_sha256']:issue(key,'record hash mismatch',True)
    if digest(p.read_bytes())!=r['output_sha256']:issue(key,'output hash mismatch',True)
    fm=re.match(r'^---\n(.*?)\n---\n',s,re.S)
    if not fm:issue(key,'missing frontmatter',True);continue
    metadata={k:json.loads(v) for k,v in (l.split(': ',1) for l in fm.group(1).splitlines())}
    if metadata.get('symbol_key')!=key or metadata.get('member_kind')!=kind:issue(key,'identity frontmatter mismatch',metadata)
    if metadata.get('tested_implementation') is not False or metadata.get('evidence')!='imported-rna-metadata-unreviewed':issue(key,'evidence scope mismatch',metadata)
    if metadata.get('source_version')!='4.4.3' or metadata.get('source_commit')!=M['source_commit']:issue(key,'version mismatch',metadata)
    if metadata.get('source_record_sha256')!=r['source_record_sha256']:issue(key,'frontmatter record hash mismatch',True)
    actual_desc=quote_description(section(s,'Source description'))
    expected_desc='\n'.join(src['description'].splitlines())
    if actual_desc!=expected_desc:issue(key,'description mismatch',{'expected':expected_desc,'actual':actual_desc})
    counts['descriptions_compared']+=1
    part=section(s,'Property metadata' if kind=='property' else 'Function metadata')
    check_record(key,src,part,{'description','enum_items_static','parameters'})
    if kind=='function':
        part=section(s,'Parameters in recorded order')
        hs=list(re.finditer(r'^### (\d+)\. (.*?) — (input|output)\n',part,re.M))
        if len(hs)!=len(src['parameters']):issue(key,'parameter count mismatch',len(hs))
        else:
            for i,(h,param) in enumerate(zip(hs,src['parameters'])):
                chunk=part[h.end():hs[i+1].start() if i+1<len(hs) else len(part)]
                if h.group(1)!=str(i+1) or unesc(h.group(2))!=param['identifier']:issue(key,'parameter order mismatch',h.group(0))
                if h.group(3)!=('output' if param.get('is_output') else 'input'):issue(key,'parameter direction mismatch',h.group(0))
                check_record(key+':'+param['identifier'],param,chunk,{'description','enum_items_static'})
                actual=quote_description(chunk)
                if actual!='\n'.join(param.get('description','').splitlines()):issue(key,'parameter description mismatch',param['identifier'])
                counts['parameters_compared']+=1
    if len(str(p))>240:issue(key,'Windows path budget exceeded',len(str(p)))
    counts['cards_compared']+=1

mds=list(D.rglob('*.md'))
for p in mds:
    p=p.resolve();s=all_text.get(p)
    if s is None:s=p.read_text(encoding='utf-8');all_text[p]=s
    if not re.match(r'^---\n.*?\n---\n',s,re.S):issue(str(p),'missing metadata',True)
    else:
        block=re.match(r'^---\n(.*?)\n---\n',s,re.S).group(1)
        fm_all={k:json.loads(v) for k,v in (l.split(': ',1) for l in block.splitlines())}
        if fm_all.get('date')!='2026-10-17' or fm_all.get('status')!='reference-metadata' or fm_all.get('implementation') is not False:
            issue(str(p),'project metadata contract',fm_all)
    if not re.search(r'^Related: ',s,re.M):issue(str(p),'missing Related line',True)
    for target in re.findall(r'(?<!\\)\[(?:\\.|[^\\\]])*\]\(([^)]+)\)',s):
        if urlparse(target).scheme:
            counts['external_links_not_requested']+=1;continue
        pathname,_,frag=target.partition('#')
        t=(p.parent/unquote(pathname)).resolve() if pathname else p
        exists=link_targets.get(t)
        if exists is None:
            exists=t.exists();link_targets[t]=exists
        if not exists:issue(str(p),'missing local link',str(t));continue
        counts['local_links_checked']+=1
        if t.suffix=='.md':graph[p].append(t)
        if frag:
            counts['local_fragments_checked']+=1
            text=all_text.get(t,t.read_text(encoding='utf-8'))
            wanted=unquote(frag)
            heads=re.findall(r'^#+\s+(.+)$',text,re.M)
            slugs=[re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in heads]
            if wanted not in heads and wanted not in slugs:issue(str(p),'missing local fragment',target)

seen=set();queue=deque([(D/'INDEX.md').resolve()])
while queue:
    p=queue.popleft()
    if p in seen:continue
    seen.add(p)
    queue.extend(t for t in graph.get(p,[]) if t.is_relative_to(D.resolve()))
unreachable=[str(p.relative_to(D.resolve())) for p in all_text if p not in seen]
if unreachable:issue('archive','unreachable Markdown',unreachable)
if len(mds)!=M['total_markdown']:issue('archive','Markdown count mismatch',len(mds))

back=json.loads((D/'Records/parent-backlinks.json').read_text(encoding='utf-8'))
for e in back['entries']:
    p=Path(e['target_type_path'])
    data=p.read_bytes()
    if digest(data)==e['expected_sha256_before_edit']:
        counts['unchanged_parent_types_checked']+=1
    else:
        text=data.decode('utf-8');marker='<!-- studio-capability-member-route -->'
        if text.count(marker)==1 and text.endswith(e['append_markdown']):
            prefix=text[:text.index(marker)].replace('\r\n','\n').rstrip()
            original_recovered=any(digest((prefix+'\n'*n).replace('\n',newline).encode())==e['expected_sha256_before_edit'] for n in range(5) for newline in ['\n','\r\n'])
            if original_recovered:counts['coordinator_backlinks_verified']+=1
            else:issue(e['owner'],'unexpected parent content beyond planned backlink',str(p))
        else:issue(e['owner'],'parent change is not exact coordinated backlink',str(p))
for l in M['licenses']:
    p=D/l['file'];src=Path(l['copied_from'])
    if p.read_bytes()!=src.read_bytes() or digest(p.read_bytes())!=l['sha256']:issue(l['file'],'license copy differs',True)
    counts['license_copies_compared']+=1

for owner in sorted(set(r['owner'] for r in records)):
    for declaration in DECL.get(owner,[]):
        p=OLD/'Sources'/declaration['path'];lines=p.read_text(encoding='utf-8').splitlines();n=declaration['line']
        if digest(p.read_bytes())!=declaration['sha256']:issue(owner,'pinned source hash changed',str(p))
        if n<1 or n>len(lines) or ('"'+owner+'"') not in '\n'.join(lines[n-1:n+3]):
            issue(owner,'owning-type source line mismatch',{'file':str(p),'line':n})
        counts['type_declaration_line_targets_checked']+=1

summary={'validated_at_utc':datetime.now(timezone.utc).isoformat(),'status':'pass' if not errors else 'fail','scope':'Conversion fidelity and retrieval structure, not behavior or quality of Blender use','counts':dict(counts),'markdown_files':len(mds),'max_card_path_characters':max(len(str(D/r['path'])) for r in records),'reachable_markdown':len(seen),'unique_local_targets':len(link_targets),'errors':errors,'warnings':warnings,'runtime_tests':False,'native_process_invoked':False,'published_webpages_read':False,'representative_conversion_review':'separate representative-review.json record; model text review, not human review; metadata claims remain imported-unreviewed'}
for p in [D/'Records/validation.json',O/'blender-members-validation.json']:
    p.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copyfile(O/'blender-members-validate.py',D/'Records/blender-members-validate.py')
print(json.dumps({k:v for k,v in summary.items() if k not in ['errors','warnings']},indent=2));print('errors',len(errors),'warnings',len(warnings));print(json.dumps(errors[:4],ensure_ascii=False,indent=2))
