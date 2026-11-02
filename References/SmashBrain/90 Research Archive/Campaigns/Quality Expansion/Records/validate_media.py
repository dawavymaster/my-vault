from pathlib import Path
from urllib.parse import unquote
import json, hashlib, re, collections
from PIL import Image

Q=Path(__file__).resolve().parents[1]
V=Q.parents[1]
def readjson(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
expected={}
for p in (Q/'Media').glob('R0*/source.json'):
    x=readjson(p)
    if x.get('local_media') and x.get('sha256'):expected[p.parent/x['local_media']]=x['sha256']
for x in readjson(Q/'References/animation_manifest.json'):
    expected[Q/x['video_path']]=x['video_sha256']
    for frame in x['frames']:
        expected[Q/'Media'/x['id']/frame['path']]=frame['sha256']
    for frame in x.get('additional_frames',[]):
        if isinstance(frame,dict) and frame.get('sha256'):
            expected[Q/'Media'/x['id']/frame['path']]=frame['sha256']
for x in readjson(Q/'Records/ui_media_manifest.json'):expected[Q/x['file']]=x['sha256']
linked=collections.defaultdict(set)
suffixes={'.png','.jpg','.jpeg','.webp','.gif','.mp4','.mov'}
for p in (Q/'References').glob('*.md'):
    for t in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',p.read_text(encoding='utf-8-sig')):
        if re.match(r'^[a-z]+:',t,re.I):continue
        dest=(p.parent/unquote(t.split('#')[0])).resolve()
        if dest.suffix.lower() in suffixes:linked[dest].add(p.stem[:4])
allpaths=set(p.resolve() for p in expected)|set(linked)
expected={p.resolve():h for p,h in expected.items()}
records=[];failures=[]
for p in sorted(allpaths):
    item={'path':str(p),'vault_relative_path':str(p.relative_to(V)).replace('\\','/'),'cited_by':sorted(linked.get(p,[])),'exists':p.exists()}
    if p.exists():
        item['bytes']=p.stat().st_size;item['sha256']=sha(p)
        if p in expected:
            item['matches_recorded_hash']=item['sha256']==expected[p]
            if not item['matches_recorded_hash']:failures.append(str(p))
        if p.suffix.lower() not in {'.mp4','.mov'}:
            try:
                with Image.open(p) as im:item['dimensions']=list(im.size);item['image_format']=im.format
            except Exception as e:item['decode_error']=str(e);failures.append(str(p))
    else:failures.append(str(p))
    records.append(item)
result={'files_checked':len(records),'recorded_hash_checks':len(expected),'failures':failures,'files':records,'linked_media_types':dict(collections.Counter(p.suffix.lower() for p in linked)),'unique_linked_media':len(linked)}
(Q/'Records/media_validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='files'},indent=2))
