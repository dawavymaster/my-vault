from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,hashlib
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';V=L.parents[2]
media=json.loads((R/'session005-media-receipt.json').read_text(encoding='utf-8'))
own_new={str((L/f['path']).resolve()).casefold() for v in media['records'] for f in v['media_files']}
sizes={v['bytes'] for v in media['records']}; candidates=[];media_count=0
for p in V.rglob('*'):
    if p.is_file() and p.suffix.lower() in ['.mp4','.mkv','.webm','.mov','.avi','.m4v']:
        media_count+=1
        if str(p.resolve()).casefold() not in own_new and p.stat().st_size in sizes:
            candidates.append(dict(path=str(p.relative_to(V)).replace('\\','/'),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
records=[]
for v in media['records']:
    result=subprocess.run(['rg','-l','--glob','*.md','--glob','*.json','--fixed-strings',v['id'],str(V)],capture_output=True,text=True,encoding='utf-8')
    assert result.returncode in [0,1],result.stderr
    hits=[]
    for line in result.stdout.splitlines():
        p=Path(line)
        if L in p.parents:
            # Exclude records and notes created/updated in this session from preexisting evidence.
            if 'session005' in p.name or p.name in ['manifest.json','source-ledger.json','INDEX.md','Session 005 evidence.md']:continue
            if p.parent==L and p.name[:2] in [str(n) for n in range(43,50)]:continue
        hits.append(str(p.relative_to(V)).replace('\\','/'))
    same=[x for x in candidates if x['sha256']==v['sha256']]
    records.append(dict(id=v['id'],preexisting_text_mentions=hits,preexisting_same_stream_hash=same,source_reuse_class='Previously discovered creator lead; newly collected and sampled' if v['id']=='jRwfcPj_-qs' else 'New ID discovery within inspected vault text scope',new_video_bytes=0 if same else v['bytes'],limitations='ID search covers Markdown/JSON. Hash duplicate search covers common video extensions with equal file size; differently encoded copies can evade binary equality. No claim of semantic dedup across all pixels.'))
out=dict(checked_utc=datetime.now(timezone.utc).isoformat(),vault=str(V),scanned_video_files=media_count,same_size_old_video_candidates=candidates,records=records,new_video_bytes=sum(x['new_video_bytes'] for x in records),prior_lead_newly_downloaded=1,existing_download_reuse=sum(bool(x['preexisting_same_stream_hash']) for x in records))
(R/'session005-dedup.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8');print(json.dumps(out,indent=2))
