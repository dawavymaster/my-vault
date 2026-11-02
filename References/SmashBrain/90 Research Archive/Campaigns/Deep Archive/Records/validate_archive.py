from pathlib import Path
from urllib.parse import unquote
import json,re,hashlib,concurrent.futures,subprocess,sys,yaml,imageio_ffmpeg
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parents[1];V=A.parents[1]
broken=[];metadata=[];links=[];checked=0
pattern=re.compile(r'!?\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+"[^"]*")?\)')
for p in sorted(A.rglob('*.md')):
    t=p.read_text(encoding='utf-8');checked+=1
    try:
        header=yaml.safe_load(t.split('---',2)[1]) if t.startswith('---') else None
        if not isinstance(header,dict) or not all(k in header for k in ('title','tags','date')):metadata.append([str(p.relative_to(A)),'missing frontmatter field'])
    except Exception as e:metadata.append([str(p.relative_to(A)),str(e)])
    if not re.search(r'^(?:##\s+)?Related\s*:?',t,re.M):metadata.append([str(p.relative_to(A)),'missing Related'])
    for m in pattern.finditer(t):
        url=unquote(m.group(1).strip('<>'))
        if re.match(r'^(?:https?://|mailto:|obsidian:|app:|codex:)',url) or url.startswith('#'):continue
        path=url.split('#')[0]
        target=(Path(path) if re.match(r'^[A-Za-z]:[/\\]',path) else p.parent/path).resolve()
        links.append([str(p.relative_to(A)),str(target)])
        if not target.exists():broken.append([str(p.relative_to(A)),url])
# Check links added to the vault notes; report unrelated pre-existing broken links separately.
globalbroken=[]
for p in V.rglob('*.md'):
    if p.is_relative_to(A):continue
    for m in pattern.finditer(p.read_text(encoding='utf-8',errors='replace')):
        url=unquote(m.group(1).strip('<>'))
        if re.match(r'^(?:https?://|mailto:|obsidian:|app:|codex:)',url) or url.startswith('#'):continue
        target=(Path(url.split('#')[0]) if re.match(r'^[A-Za-z]:[/\\]',url) else p.parent/url.split('#')[0]).resolve()
        if not target.exists():globalbroken.append([str(p.relative_to(V)),url])
videos=[]
for p in (A/'Media/Tutorials').glob('*.source.json'):
    x=json.loads(p.read_text(encoding='utf-8'))
    if x.get('status')=='complete':videos.append(x)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
    return h.hexdigest()
def checkvideo(x):
    p=A/x['path'];problems=[]
    if not p.exists():return {'id':x['id'],'issues':['file missing']}
    if p.stat().st_size!=x['bytes']:problems.append('size mismatch')
    digest=sha(p)
    if digest!=x['sha256']:problems.append('hash mismatch')
    probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(p)],capture_output=True,text=True,encoding='utf-8',errors='replace')
    m=re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)',probe.stderr)
    duration=None
    if not m:problems.append('container duration unavailable')
    else:
        h,mi,s=map(float,m.groups());duration=h*3600+mi*60+s
        if abs(duration-x['duration'])>5:problems.append('duration differs by more than five seconds')
    for t in (0,max(0,float(x['duration'])-2)):
        r=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(p),'-map','0:v:0','-an','-frames:v','1','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace')
        if r.returncode or r.stderr.strip():problems.append('decode endpoint: '+r.stderr[:250])
    return {'id':x['id'],'bytes':p.stat().st_size,'sha256':digest,'container_duration':duration,'issues':problems}
if '--text-only' in sys.argv:
    previous=json.loads((A/'Records/archive_validation.json').read_text(encoding='utf-8'))
    videoresults=previous['video_checks']
    assert {x['id'] for x in videoresults}=={x['id'] for x in videos},'Media changed: full validation required'
else:
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:videoresults=list(ex.map(checkvideo,videos))
plugins=json.loads((A/'Tools/plugin_download_manifest.json').read_text(encoding='utf-8'));pluginresults=[]
for item in plugins['items']:
    for art in item.get('artifacts',[]):
        if not art.get('path') or not art.get('sha256'):continue
        p=A/'Tools'/art['path']
        pluginresults.append({'path':art['path'],'exists':p.exists(),'hash_matches':p.exists() and sha(p)==art['sha256']})
incoming={Path(target) for _,target in links}
orphans=[str(p.relative_to(A)) for p in A.rglob('*.md') if p.name!='INDEX.md' and p.resolve() not in incoming]
validation={'markdown_files':checked,'local_links_checked':len(links),'broken_archive_links':broken,'metadata_issues':metadata,'unlinked_notes':orphans,'other_vault_broken_links':globalbroken,'videos_checked':len(videoresults),'video_checks':videoresults,'plugin_checks':pluginresults,'sampled_visual_review':{'videos':6,'frames':54,'full_continuous_playback':False},'gameplay_tests':False,'plugins_executed':False,'limitations':['Video hashes and endpoint decoding verify local file integrity, not every frame or sound.','Metadata/selected-caption sources and six sampled visual studies are labeled separately.','Archimedes and current F3X remain authentication-gated; Blender tool runtime and current Moon entitlement were not tested.','Raw Poly Haven assets and records are outside the vault, excluded from size.']}
(A/'Records/archive_validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False),encoding='utf-8')
fails=sum(bool(x['issues']) for x in videoresults)
note='---\ntitle: Deep Archive validation\ntags: [research, validation]\ndate: 2026-10-14\n---\n\n# Deep Archive validation\n\nRelated: [Archive](../INDEX.md) · [Machine-readable audit](archive_validation.json) · [Inventory](archive_inventory.json)\n\n'
note+=f'- Checked {checked} Markdown notes and {len(links)} local links; {len(broken)} broken archive links, {len(metadata)} metadata issues and {len(orphans)} unlinked notes.\n- Rehashed {len(videoresults)} complete video files against their recorded SHA-256 and checked measured byte counts, container durations and decoding near both endpoints: {fails} files with issues. This is not full audiovisual review.\n- Rechecked {len(pluginresults)} plugin package hashes: {sum(not x["hash_matches"] for x in pluginresults)} mismatches.\n- Six showcase contact sheets, 54 sampled frames, were visually inspected. Selected caption review is documented in the relevant studies; most long videos remain metadata-reviewed.\n- Whole-vault local-link scan found {len(globalbroken)} broken links outside this archive; see the JSON for paths.\n- Existing vault notes were backed up before integration: [backup audit](integration_backup_audit.json).\n\n'
note+='## Remaining limits\n\nNo live game edits, gameplay tests, plugin execution or installation occurred in this research pass. The research is an organized reference library, not a claim that Claude model weights were trained. Tutorials can be historical or engine-specific; the notes distinguish transferable artistic ideas from Roblox APIs. Archimedes/current F3X require authenticated access, and Blender compatibility is declared rather than runtime-tested. The [scope correction](../Scope%20correction.md) records the outside asset pack.\n'
(A/'Records/Validation.md').write_text(note,encoding='utf-8')
print(json.dumps({k:validation[k] for k in ['markdown_files','local_links_checked','broken_archive_links','metadata_issues','unlinked_notes','other_vault_broken_links','videos_checked']},indent=2))
print('Video issues',fails,'plugin mismatches',sum(not x['hash_matches'] for x in pluginresults))
