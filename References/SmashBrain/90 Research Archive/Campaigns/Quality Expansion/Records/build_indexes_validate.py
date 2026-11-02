from pathlib import Path
import json, re, urllib.parse, hashlib, datetime

Q = Path(__file__).resolve().parents[1]
def read(p):
    return p.read_text(encoding='utf-8-sig')
def data(p):
    return json.loads(read(p))
def link(p):
    return urllib.parse.quote(str(p).replace('\\', '/'), safe='/')
def prose(s):
    s = re.sub(r'^---\s*\n.*?\n---\s*\n', '', s, flags=re.S)
    s = re.sub(r'```.*?```', '', s, flags=re.S)
    s = re.sub(r'^#{1,6} .*$', '', s, flags=re.M)
    s = re.sub(r'^Related:.*$', '', s, flags=re.M)
    s = re.sub(r'!\[[^\]]*\]\([^\n]*?\)', '', s)
    s = re.sub(r'\[([^\]]+)\]\([^\n]*?\)', r'\1', s)
    s = re.sub(r'https?://\S+', '', s)
    return s
def words(s):
    return len(re.findall(r"[A-Za-z0-9]+(?:['’\-][A-Za-z0-9]+)*", prose(s)))
def reference_body(s, n):
    if n <= 25:
        return s.split('## Independent visual analysis and adaptation', 1)[1].split('**Recommendation confidence:**')[0]
    if n <= 50:
        return s[s.index('### '):]
    if n <= 75:
        return s.split('## Original visual analysis and application', 1)[1]
    return s[s.index('## '):].split('\nRelated:')[0]

manifests = [data(Q/'References/R001-R025 manifest.json'), data(Q/'References/animation_manifest.json'), data(Q/'References/R051-R075 manifest.json')['notes'], data(Q/'References/R076-R100 manifest.json')]
refs = []
for group in manifests:
    for x in group:
        rid = x['id']; n = int(rid[1:])
        filename = x.get('note') or x.get('note_relative_path') or x.get('file')
        p = Q/'References'/Path(filename).name
        s = read(p)
        body = reference_body(s,n)
        refs.append({'id':rid,'title':x['title'],'note':str(p.relative_to(Q)).replace('\\','/'),
            'substantive_words':words(body),'resolution':x.get('resolution') or x.get('source_resolution') or x.get('review_resolution'),
            'source_url':x.get('video_url') or x.get('source_url') or x.get('source_page'),
            'review_scope':x.get('review_scope') or x.get('review_status'),
            'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
refs.sort(key=lambda x:x['id'])
assert [x['id'] for x in refs] == [f'R{i:03d}' for i in range(1,101)]
(Q/'Records/combined_reference_manifest.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

intro = '''---
title: Quality expansion reference index
tags: [research, references, index]
date: 2026-10-14
---

# Quality expansion reference index

Related: [Expansion index](INDEX.md) · [Character index](Character%20index.md)

100 visual studies. Every note contains at least 900 words of original analysis and proposed application, excluding its evidence header, headings, links, and standard disclaimer. Saved media dimensions and timestamps are evidence; editable camera, rig, shader, font, and spacing values cannot be recovered exactly from compressed images. Measured pixels are distinguished from visual estimates. Video studies inspect documented samples rather than claiming continuous viewing, audio review, or live gameplay testing. UI concepts are not automatically shipped game interfaces.

The [combined machine-readable manifest](Records/combined_reference_manifest.json) records independent word counts and note hashes. Original lane manifests preserve media provenance, timestamps, source links, and media hashes. The [validation report](Records/Validation.md) records current checks and limitations.

'''
sections = [(1,25,'Roblox games, developers and visual quality'),(26,50,'Animation and cinematography'),(51,75,'VFX, non-mesh effects and modeling'),(76,100,'UI composition and Figma translation')]
out=[intro]
for a,b,title in sections:
    selected=[x for x in refs if a<=int(x['id'][1:])<=b]
    out += [f'## {title}\n\n',f'{len(selected)} studies; {sum(x["substantive_words"] for x in selected):,} substantive words.\n\n','| ID | Study | Words | Saved source dimensions |\n|---|---|---:|---|\n']
    for x in selected:
        res=x['resolution'];res=' × '.join(map(str,res)) if isinstance(res,list) else str(res or 'See evidence note')
        out.append(f'| {x["id"]} | [{x["title"]}]({link(x["note"])}) | {x["substantive_words"]:,} | {res} |\n')
    out.append('\n')
(Q/'Reference index.md').write_text(''.join(out),encoding='utf-8')

roster=data(Q/'Records/roster.json')
characters=[]
for i,x in enumerate(roster):
    p=Q/'Characters'/(x['name']+'.md')
    if not p.exists():
        candidates=[p for p in (Q/'Characters').glob('*.md') if p.stem.casefold()==x['name'].casefold()]
        p=candidates[0] if candidates else p
    characters.append({'index':i,'name':x['name'],'file':str(p.relative_to(Q)).replace('\\','/'),'exists':p.exists(),'words':words(read(p)) if p.exists() else 0})
(Q/'Records/character_inventory.json').write_text(json.dumps(characters,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
out=['''---
title: Quality expansion character index
tags: [research, characters, index]
date: 2026-10-14
---

# Quality expansion character index

Related: [Expansion index](INDEX.md) · [Original hero index](../../Heroes/INDEX.md)

Research dossiers for the 141 names in the existing hero index. Inclusion describes the vault roster, not a fresh verification that every character is fully implemented or playable. Canon and licensed adaptations are separated from original SMASH proposals. Study lists identify material to examine; they do not claim that entire films, series, or comic runs were watched or read. Character-specific source limitations remain in each dossier.

| Character | Research dossier | Existing project note |
|---|---|---|
''']
for c,x in zip(characters,roster):
    out.append(f'| {c["name"]} | [Dossier]({link(c["file"])}) | [Project note](../../Heroes/{x["note"]}) |\n')
(Q/'Character index.md').write_text(''.join(out),encoding='utf-8')

broken=[];missing_meta=[];duplicate_paragraphs={};all_notes=list(Q.rglob('*.md'))
for p in all_notes:
    s=read(p)
    if not s.startswith('---') or 'Related:' not in s:
        missing_meta.append(str(p.relative_to(Q)))
    for target in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',re.sub(r'```.*?```','',s,flags=re.S)):
        target=target.strip().strip('<>')
        if re.match(r'^[a-z]+:',target,re.I) or target.startswith('#'):continue
        target=urllib.parse.unquote(target.split('#')[0])
        if target and not (p.parent/target).exists():broken.append({'note':str(p.relative_to(Q)),'target':target})
    if p.parent.name=='References':
        for paragraph in s.split('\n\n'):
            clean=' '.join(prose(paragraph).split())
            if words(clean)>=90:
                duplicate_paragraphs.setdefault(hashlib.sha256(clean.encode()).hexdigest(),[]).append(str(p.relative_to(Q)))
duplicates=[v for v in duplicate_paragraphs.values() if len(set(v))>1]
report={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reference_count':len(refs),'reference_total_substantive_words':sum(x['substantive_words'] for x in refs),'reference_minimum_substantive_words':min(x['substantive_words'] for x in refs),'references_below_900':[x['id'] for x in refs if x['substantive_words']<900],'roster_count':len(roster),'character_files_present':sum(x['exists'] for x in characters),'missing_characters':[x['name'] for x in characters if not x['exists']],'characters_below_650':[x['name'] for x in characters if x['exists'] and x['words']<650],'character_total_words_including_source_labels':sum(x['words'] for x in characters),'broken_local_links':broken,'missing_frontmatter_or_related':missing_meta,'repeated_reference_paragraphs_90_words_or_more':duplicates,'workflow_words':{p.name:words(read(p)) for p in (Q/'Workflows').glob('*.md')}}
(Q/'Records/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['missing_characters','broken_local_links','repeated_reference_paragraphs_90_words_or_more']},ensure_ascii=False,indent=2))
print('Broken local links:',len(broken),'Repeated long reference paragraphs:',len(duplicates))
