from pathlib import Path
import urllib.request, json, hashlib, datetime, concurrent.futures, re
O=Path(__file__).parent
T=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/05 Models and Materials/Motion Atlas/Blender Python API Reference')
for p in ['Records','Licenses','Sources']:(T/p).mkdir(parents=True,exist_ok=True)
def fetch(u):
    req=urllib.request.Request(u,headers={'User-Agent':'SmashBrain-reference-archive/1.0'})
    return urllib.request.urlopen(req,timeout=45).read()
commit=json.loads(fetch('https://api.github.com/repos/blender/blender/commits/v4.4.3'))['sha']
assert commit.startswith('802179c51ccc'),commit
tree_data=fetch('https://api.github.com/repos/blender/blender/git/trees/'+commit+'?recursive=1')
tree=json.loads(tree_data);assert not tree.get('truncated')
(O/'blender-api-source-tree.json').write_bytes(tree_data)
prefixes=('source/blender/makesrna/','source/blender/python/','doc/python_api/')
extra={'COPYING','README.md','AUTHORS','doc/license/GPL-license.txt','doc/license/GPL3-license.txt','scripts/modules/bpy_types.py','scripts/modules/rna_info.py'}
# Preserve textual corresponding sources, not images, icons or assets.
paths=[e for e in tree['tree'] if e['type']=='blob' and (e['path'] in extra or (e['path'].startswith(prefixes) and Path(e['path']).suffix in {'.cc','.c','.hh','.h','.py','.rst','.txt','.md','.in'}))]
def grab(e):
    p=e['path'];url='https://raw.githubusercontent.com/blender/blender/'+commit+'/'+p
    localp=p+'.txt' if p.endswith('.md') else p
    dst=T/'Sources'/localp
    raw=dst.read_bytes() if dst.exists() else fetch(url)
    actual_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    assert actual_blob==e['sha'],p
    dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(raw)
    text=raw.decode('utf-8',errors='replace')
    identifiers=re.findall(r'SPDX-License-Identifier:\s*([^\r\n*]+)',text[:8000])
    return {'path':p,'source_url':url,'repository_blob_sha1':e['sha'],'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'spdx':identifiers,'local':'Sources/'+localp,'extension_change':'Markdown source retained as .md.txt with identical bytes to prevent false Obsidian note indexing' if p.endswith('.md') else None}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:records=list(ex.map(grab,paths))
for p in ['COPYING','README.md','AUTHORS','doc/license/GPL-license.txt','doc/license/GPL3-license.txt']:
    localp=p+'.txt' if p.endswith('.md') else p
    src=T/'Sources'/localp
    if src.exists():(T/'Licenses'/Path(localp).name).write_bytes(src.read_bytes())
data={'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'version':'4.4.3','commit':commit,
      'repository':'https://github.com/blender/blender','source_version_url':'https://github.com/blender/blender/tree/'+commit,
      'tree_sha256':hashlib.sha256(tree_data).hexdigest(),'records':records,
      'license_basis':'Official v4.4.3 COPYING/README and individual SPDX headers. GPL source-derived RNA metadata; not manual CC-BY-SA.',
      'source_scope':'Text files in makesrna, python API implementations and doc/python_api plus bpy_types.py, rna_info.py and upstream attribution/licenses; not complete Blender source tree or published HTML docs.'}
(T/'Records/source-acquisition.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
(O/'blender-api-source-acquisition.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'version':data['version'],'commit':commit,'files':len(records),'bytes':sum(r['bytes'] for r in records),'licenses':sorted(set(x for r in records for x in r['spdx']))}))
