from pathlib import Path
from urllib.parse import quote
import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parents[1]; V=A.parents[1]
def link(p,base=A):return quote(p.relative_to(base).as_posix(),safe='/')
def front(title,tags='research, index'):
    return '---\ntitle: '+json.dumps(title)+'\ntags: ['+tags+']\ndate: 2026-10-14\n---\n\n# '+title+'\n\n'
def title(p):
    t=p.read_text(encoding='utf-8');m=re.search(r'^title:\s*["\']?(.*?)["\']?\s*$',t,re.M)
    return m.group(1) if m else p.stem
studyfiles=sorted((A/'Studies').rglob('*.md'))
studyfiles=[p for p in studyfiles if p.name!='INDEX.md']
s=front('Deep Archive study index')+'Related: [Archive](../INDEX.md) · [Media library](../Media/INDEX.md)\n\n'
for label,filterfn in [
 ('Curricula',lambda p:'curriculum INDEX' in p.name),
 ('Battlegrounds and combat',lambda p:p.name.startswith('BG') or p.parent.name=='Combat' or 'Battlegrounds showcase' in p.name),
 ('Animation, cinematography and production',lambda p:p.name.startswith('AN')),
 ('VFX, modeling and arenas',lambda p:p.name.startswith('VE') or p.parent.name=='Modeling'),
 ('TikTok field research',lambda p:'TikTok' in p.name),
 ('UI production',lambda p:'Figma handoff' in p.name)]:
    s+='## '+label+'\n\n'
    for p in studyfiles:
        if filterfn(p):s+='- ['+title(p)+']('+link(p,A/'Studies')+')\n'
    s+='\n'
(A/'Studies/INDEX.md').write_text(s,encoding='utf-8')
records=[]
for p in sorted((A/'Media/Tutorials').glob('*.source.json')):
    x=json.loads(p.read_text(encoding='utf-8'))
    if x.get('status')=='complete':records.append(x)
hours=sum(x['duration'] for x in records)/3600; nbytes=sum(x['bytes'] for x in records)
categories={}
for fn,label in [('animation_media_candidates.json','Animation and production'),('animation_extra_workshop_candidates.json','Animation workshops'),('vfx_media_candidates.json','VFX, models and maps'),('battlegrounds_media_candidates.json','Battlegrounds'),('combat_craft_media_candidates.json','Combat craft'),('ui_finish_media_candidates.json','UI and Figma')]:
    p=A/'Records'/fn
    if not p.exists():continue
    raw=json.loads(p.read_text(encoding='utf-8'));items=raw if isinstance(raw,list) else raw.get('candidates',raw.get('videos',raw.get('items',[])))
    for x in items:
        ident=x.get('youtube_id') or x.get('video_id')
        url=x.get('url') or x.get('source_url') or x.get('webpage_url','')
        if not ident and 'watch?v=' in url:ident=url.split('watch?v=')[-1].split('&')[0]
        if not ident:ident=x.get('id')
        if ident:categories[ident]=label
media=front('Tutorial and reference video library')+'Related: [Archive](../INDEX.md) · [Studies](../Studies/INDEX.md) · [Visual observations](../Studies/Battlegrounds%20showcase%20visual%20observations.md)\n\n'
media+=f'This expansion contains **{len(records)} complete videos, {hours:.2f} hours, {nbytes/1e9:.3f} GB**. Each file has source metadata, a measured byte count and SHA-256. The table lists evidence boundaries: downloading does not mean full viewing. Source captions were inspected only where a study says so. Six showcase contact sheets were visually reviewed. Files are local research copies; no asset reuse or redistribution license is implied.\n\n'
for category in list(dict.fromkeys(categories.values())):
    media+='## '+category+'\n\n| Video and source | Duration | Local copy | Review scope |\n|---|---:|---|---|\n'
    for x in records:
        if categories.get(x['id'])!=category:continue
        d=int(x['duration']); dur=f'{d//3600}:{d//60%60:02d}:{d%60:02d}'
        visual=x['id'] in ['TTN-C_7ErSY','gu53N1UV_a8','Fl772eoQ4aY','AJ5K1mJXAOE','DgZ_UV-xAZw','RZqg9_snViY']
        media+='| ['+x['title'].replace('|','—')+']('+x['source_url']+') | '+dur+' | [MP4]('+quote('Tutorials/'+x['id']+'.mp4')+') · [record]('+quote('Tutorials/'+x['id']+'.source.json')+') | '+('Nine sampled frames inspected' if visual else 'Metadata; selected captions only where noted in study')+' |\n'
    media+='\n'
media+='## TikTok follow-up\n\nFour additional local clips (167.77 seconds; 13,541,829 bytes) are cataloged separately: [TikTok library](TikTok/INDEX.md). These bring the combined local video count to 84.\n\n'
(A/'Media/INDEX.md').write_text(media,encoding='utf-8')
bodywords=0
for p in studyfiles:
    if 'INDEX' in p.name:continue
    text=p.read_text(encoding='utf-8'); text=re.sub(r'^---\n.*?\n---\n','',text,flags=re.S)
    bodywords+=len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",text))
vaultbytes=sum(p.stat().st_size for p in V.rglob('*') if p.is_file())
index=front('SMASH Universe Deep Archive')+'Related: [Vault](../../INDEX.md) · [Previous Quality Expansion](../Quality%20Expansion/INDEX.md) · [Scope correction](Scope%20correction.md)\n\n'
index+='A research and tutorial expansion for SMASH Universe, understood as a superhero arena/battlegrounds fighter in the same broad genre as Jujutsu Shenanigans. The archive connects spectacle to repeated combat: moveset identity, attack commitment, defensive choices, movement, multiplayer fairness, readable feedback and arenas that support fighting. These notes add reference knowledge; they do not claim live game changes or retraining of model weights.\n\n'
index+=f'Current inventory: **{len(records)} new complete videos ({hours:.2f} hours; {nbytes/1e9:.3f} GB)** and **{len([p for p in studyfiles if "INDEX" not in p.name])} study notes** containing approximately **{bodywords:,} body-text words** (including study headings, links and evidence labels). The whole vault is approximately **{vaultbytes/1e9:.2f} GB** in decimal units. Media accounts for most of the size. The mistaken raw asset collection is outside the vault and excluded.\n\n'
index+='## Start with a question\n\n- [Battlegrounds curriculum](Studies/Battlegrounds%20combat%20curriculum%20INDEX.md): movesets, counterplay, attack readability, network fairness, destruction and learning.\n- [Animation and production curriculum](Studies/Animation%20and%20production%20curriculum%20INDEX.md): contact, momentum, rigs, transitions, cameras, sound and UI.\n- [VFX, modeling and map curriculum](Studies/VFX%20modeling%20and%20map%20curriculum%20INDEX.md): nonmesh effects, energy paths, topology, UVs, Kahndaq, Gotham and Metropolis.\n- [All study notes](Studies/INDEX.md): includes advanced combat craft, modeling QA and UI handoff.\n- [Six visually inspected showcases](Studies/Battlegrounds%20showcase%20visual%20observations.md): timestamped observations with explicit limits.\n- [Video library](Media/INDEX.md): source links, local playback, durations and evidence scope.\n- [How Claude should use this archive](How%20to%20use%20this%20archive.md): bounded retrieval and evidence discipline.\n\n'
index+='## Tools and scope\n\n- [Plugins and tools](Tools/Plugins%20and%20tools.md): seven official release files downloaded, one existing Moon package archived, Rigify inventory, and authentication/compatibility limits. These packages were not installed or executed.\n- [VFX bootstrap compatibility](Tools/VFX%20bootstrap%20compatibility.md): the supplied bootstrap is reference text; its version and command assumptions need checking before use.\n- [Scope correction](Scope%20correction.md): written research and tutorial/reference videos are the chosen scope; the unwanted models/materials/HDRIs are preserved outside the vault.\n- [Validation](Records/Validation.md): file integrity, links, metadata and remaining limitations.\n\n'
index+='## Applying the research later\n\nPreserve the approved locomotion and the animation reversion. Only G abilities may stun or knock down. Reuse Inked Steel/Theme089 and measured UI values; use Blender for authorized animation/modeling and Figma for relevant flat art and interface work. The research proposes exercises, not automatic changes. Validate any future implementation during actual multiplayer gameplay. A current documentation page, a historical developer talk, a sampled reference frame and a tested game behavior are different evidence types.\n'
index+='\n## Authenticated TikTok follow-up\n\n[Field notes](Studies/TikTok%20VFX%20and%20combat%20animation%20field%20notes.md) and [TikTok library](Media/TikTok/INDEX.md): 48 discovery leads, four additional verified videos, and six sampled references. Combined local videos: 84 (80 YouTube + 4 TikTok). [TikTok validation](Records/tiktok_validation.json).\n'
(A/'INDEX.md').write_text(index,encoding='utf-8')
(A/'Records/archive_inventory.json').write_text(json.dumps({'videos':len(records),'video_hours':hours,'video_bytes':nbytes,'study_notes':len([p for p in studyfiles if 'INDEX' not in p.name]),'study_body_words_with_labels':bodywords,'vault_bytes_at_index_build':vaultbytes,'categories':categories},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'videos':len(records),'hours':hours,'vault_GB':vaultbytes/1e9,'study_words':bodywords}))
