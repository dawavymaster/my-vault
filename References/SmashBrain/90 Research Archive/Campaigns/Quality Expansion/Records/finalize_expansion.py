from pathlib import Path
import json, re, runpy, shutil, datetime, collections, hashlib
import yaml

Q=Path(__file__).resolve().parents[1]
V=Q.parents[1]
roster=json.loads((Q/'Records/roster.json').read_text(encoding='utf-8'))
assert len(roster)==141
assert all((Q/'Characters'/(x['name']+'.md')).exists() for x in roster),'Character coverage incomplete'

runpy.run_path(str(Q/'Records/build_source_catalog.py'))
runpy.run_path(str(Q/'Records/build_indexes_validate.py'))
report=json.loads((Q/'Records/validation.json').read_text(encoding='utf-8'))
media=json.loads((Q/'Records/media_validation.json').read_text(encoding='utf-8'))
sources=json.loads((Q/'Records/source_catalog.json').read_text(encoding='utf-8'))
assert not report['references_below_900']
assert not report['characters_below_650']
assert not media['failures']

def count_body(s):
    s=re.sub(r'^---\s*\n.*?\n---\s*\n','',s,flags=re.S)
    s=re.sub(r'^#{1,6} .*|^Related:.*','',s,flags=re.M)
    s=re.sub(r'!\[[^\]]*\]\([^\n]*?\)','',s)
    s=re.sub(r'\[([^\]]+)\]\([^\n]*?\)',r'\1',s)
    return len(re.findall(r"[A-Za-z0-9]+(?:['’\-][A-Za-z0-9]+)*",s))

paragraphs=collections.defaultdict(list)
yaml_errors=[]
for p in Q.rglob('*.md'):
    s=p.read_text(encoding='utf-8-sig')
    try:
        assert s.startswith('---')
        meta=yaml.safe_load(s.split('---',2)[1])
        assert all(k in meta for k in ['title','tags','date'])
    except Exception as e:yaml_errors.append({'note':str(p.relative_to(Q)),'error':str(e)})
    assert '\ufffd' not in s, 'Unicode replacement character: '+str(p)
    if p.parent.name=='Characters':
        for para in s.split('\n\n'):
            clean=' '.join(para.split())
            if len(clean.split())>=90:paragraphs[clean].append(p.name)
assert not yaml_errors, yaml_errors
character_duplicates=[x for x in paragraphs.values() if len(x)>1]

total=report['reference_total_substantive_words']
minimum=report['reference_minimum_substantive_words']
workflow_total=sum(report['workflow_words'].values())
validation=f'''---
title: Quality expansion validation
tags: [research, validation, evidence]
date: 2026-10-14
---

# Quality expansion validation

Related: [Expansion index](../INDEX.md) · [Reference index](../Reference%20index.md) · [Character index](../Character%20index.md)

## Delivered and counted

- **100 numbered visual reference studies**, IDs R001–R100, with **{total:,} substantive words** in total and **{minimum:,} words in the shortest**. All meet the requested 900-word minimum. Counts exclude evidence headers, headings, link destinations, and standard reference footer text according to each lane's documented body boundaries.
- **141 character dossiers**, matching all 141 names from the existing hero index. Every file passes the independent 650-word floor; lane manifests retain stricter substantive counts and source-coverage details. The 650-word floor is an internal quality check, not a substitute for the user's 900-word requirement on the separate visual reference studies.
- **{len(report['workflow_words'])} production/retrieval guides**, totaling **{workflow_total:,} words** under the same general prose counter. Animation and VFX reading paths each exceed 10,000 words when their 25 reference studies are included. Earlier dedicated 10,000-plus-word deep dives remain available in the vault.
- **{len(sources)} unique external source URLs** in the citation catalog. These include creator videos, publisher character/media pages, institutional material, official documentation, and tool sources. A citation is not a claim of full-media consumption.
- **{media['unique_linked_media']} unique locally linked media files** across the reference notes, including **{media['linked_media_types'].get('.mp4',0)+media['linked_media_types'].get('.mov',0)} videos**, **{media['linked_media_types'].get('.gif',0)} GIFs**, and image/contact-sheet evidence. Some VFX studies reuse already saved vault media; these are not miscounted as new downloads.

## Verification performed

The reference manifest independently recounts the analysis bodies and checks ID uniqueness. Local links are resolved from their actual note location with URL-decoded paths. YAML metadata and UTF-8 text were checked. Exact repeated paragraphs of at least 90 words were checked in reference notes and character notes. Media verification inspected **{media['files_checked']} files** and compared **{media['recorded_hash_checks']} recorded hashes**, with **zero missing, undecodable, or mismatched files** in that audit.

Root additionally spot-checked the Flash planetary-scale and Galaxy Burst contact sheets against their written observations. These matched the described framing and sample timestamps. Lane authors inspected the media identified by their individual evidence records. This is a distributed, sampled visual review, not a claim that root personally watched every complete video.

The final machine-readable checks are [validation JSON](validation.json), [media validation](media_validation.json), [reference manifest](combined_reference_manifest.json), [character inventory](character_inventory.json), [combined character manifest](combined_character_manifest.json), and [source catalog](source_catalog.json). The scripts in this folder make future recounting possible. Character-lane manifests preserve author-specific source and word-count records. The combined character audit confirms exactly one entry per roster character and checks all available lane-recorded hashes against the saved dossiers.

## Limits that remain explicit

Video analysis uses documented samples. It does not establish every intermediate pose, exact lap count where samples are insufficient, continuous playback quality, audio mixing, or multiplayer performance. Source dimensions are exact for the saved files; camera lenses, particle counts, editable layout values, and source rigs are not recoverable pixel-perfect specifications. Proposals are labeled as new design choices.

Character study lists are verified routes into media, not claims that every comic, film, show, or episode was fully consumed. Several official pages were available only through indexed extracts or had restricted direct access; affected dossiers retain those boundaries. Original characters, real people, mythology, and franchise characters use different evidence standards rather than fabricated shared canon.

The 141-character roster comes from the vault and does not certify current playability. Existing gameplay notes may be stale. Unknown move descriptions, version conflicts, and installation-versus-playtest distinctions remain in the relevant dossiers. No live Studio code, animations, maps, damage, controls, or published game state changed during this research. No plugin was installed, purchased, or enabled.

Earlier TikTok and Save4k access limitations remain documented in the existing research notes. This collection does not relabel inaccessible posts as watched. Public source links and local evidence are research references; any future asset reuse requires appropriate rights and a separate implementation decision.

## Maintenance

Use [the retrieval workflow](../Workflows/Using%20this%20knowledge%20base.md) to select focused notes for a task. Saving this library provides context for Claude and Codex; it does not fine-tune model weights. Update a specific source or implementation status when new evidence arrives instead of treating every research proposal as a standing instruction to change the game.
'''
(Q/'Records/Validation.md').write_text(validation,encoding='utf-8')

additions={
'INDEX.md': '\n## Quality research expansion — 2026-10-14\n\n- [Quality Expansion](Research/Quality%20Expansion/INDEX.md): 100 detailed visual studies, the 141-character research database, production curricula, UI/Figma, and a source-verified tooling review. Research and proposals are separate from live implementation.\n',
'91 Shared References/Reference Collections/INDEX.md': '\n## Quality Expansion — 2026-10-14\n\n- [100 visual reference studies](../Research/Quality%20Expansion/Reference%20index.md): Roblox games and studios, animation/cinematography, VFX/modeling, and UI. Every study exceeds 900 substantive words and links evidence.\n- [Source catalog](../Research/Quality%20Expansion/Source%20catalog.md): creator, publisher, institutional and technical sources linked to their research notes.\n',
'14 Studio Production/Workflows/INDEX.md': '\n## Quality Expansion — 2026-10-14\n\n- [Production curricula](../Research/Quality%20Expansion/INDEX.md): animation principles, Blender, cutscene directing, VFX/modeling, gameplay quality, UI/Figma and tools.\n- [Using the knowledge base](../Research/Quality%20Expansion/Workflows/Using%20this%20knowledge%20base.md): focused retrieval, evidence boundaries and efficient subagent collaboration.\n',
'04 Characters and Pop Culture/SMASH Roster/INDEX.md': '\n## Character research expansion — 2026-10-14\n\n- [141-character research database](../Research/Quality%20Expansion/Character%20index.md): version-aware identity, verified media study targets, animation/VFX direction, cinematic and audio proposals. These dossiers complement the project notes and do not certify current playability.\n',
'11 UI and UX/SMASH UI/INDEX.md': '\n## UI research expansion — 2026-10-14\n\n- [UI creation and Figma curriculum](../Research/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md): components, tokens, layouts, shaped meters, damage feedback, accessibility and gameplay review, preserving Inked Steel.\n- [Reference studies R076–R100](../Research/Quality%20Expansion/Reference%20index.md): 25 detailed UI studies with local images and coordinate grids. Portfolio concepts are distinguished from shipped interfaces.\n',
'99 Vault Administration/Rules/Owner preferences.md': '\n## Broad quality research — 2026-10-14\n\n- Owner requested a major knowledge-base expansion covering successful Roblox games/developers/studios, UI, VFX, cutscenes, animation, Blender modeling, Figma, gameplay, and useful tools for ChatGPT/Claude/Studio.\n- Required at least 100 references with at least 900 words each, plus an extensive database for every roster character and further UI training material. Detailed observation must remain truthful: measured file dimensions and timestamps are separate from estimates or proposed settings.\n- Use sustained research and parallel helpers, then integrate usable notes and references. This is research authorization, not permission to reapply reverted animation work, install plugins, or change gameplay. See [Quality Expansion](../Research/Quality%20Expansion/INDEX.md).\n',
'99 Vault Administration/History/Owner feedback log.md': '\n## Quality research request — 2026-10-15 UTC\n\n- Owner requested the largest knowledge-base expansion so far: successful Roblox production, at least 100 references with 900 words each, all-character media/canon research, Blender, animation fundamentals, UI/Figma, gameplay and plugin potential. The request was made on 2026-10-14 local time. [Research collection](../Research/Quality%20Expansion/INDEX.md).\n',
'99 Vault Administration/History/Timeline.md': f'\n## Quality research expansion — 2026-10-15 UTC\n\n- Completed [Quality Expansion](../Research/Quality%20Expansion/INDEX.md): 100 visual studies ({total:,} substantive words; minimum {minimum}), 141 roster dossiers, {len(report["workflow_words"])} curricula/retrieval guides, and {len(sources)} unique cited external URLs. Four research lanes were used, including root. Media audit checked {media["files_checked"]} files and {media["recorded_hash_checks"]} recorded hashes without failures. Local indexes, source catalog and validation records were added; previous notes were backed up before integration. Research only: no live gameplay/animation changes or plugin installations.\n',
'99 Vault Administration/History/Open issues.md': '\n## Quality research boundaries — 2026-10-15 UTC\n\n- [Quality Expansion validation](../Research/Quality%20Expansion/Records/Validation.md) records sampled-media scope, restricted source access, and character-version gaps. These are research limitations, not newly diagnosed live-game defects.\n- Current playability of the 141-note roster was not reverified. Unknown legacy move descriptions and conflicting historical notes must be checked against Studio before future implementation. Tool candidates are researched, not installed or runtime-tested.\n'
}
backup=Path(r'C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/output/quality-expansion-backups-20261014')
for rel,addition in additions.items():
    p=V/rel;s=p.read_text(encoding='utf-8-sig');marker=addition.strip().splitlines()[0]
    if marker in s:continue
    dest=backup/rel;dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists():shutil.copy2(p,dest)
    p.write_text(s.rstrip()+'\n'+addition,encoding='utf-8')

runpy.run_path(str(Q/'Records/build_indexes_validate.py'))
report=json.loads((Q/'Records/validation.json').read_text(encoding='utf-8'))
report['yaml_errors']=yaml_errors
report['character_repeated_paragraphs_90_words_or_more']=character_duplicates
report['unique_external_source_urls']=len(sources)
report['integration_complete_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
report['existing_notes_updated']=list(additions)
(Q/'Records/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not report['broken_local_links'], report['broken_local_links']
assert not report['missing_frontmatter_or_related'], report['missing_frontmatter_or_related']
assert not report['repeated_reference_paragraphs_90_words_or_more']
print('Final integration complete; all local links resolve.')
