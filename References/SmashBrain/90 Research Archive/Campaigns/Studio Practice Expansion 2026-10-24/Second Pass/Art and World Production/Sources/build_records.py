"""Rebuild evidence/output records for this owned research folder only."""
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import unquote
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent.parent
NOW = datetime.now(timezone.utc).isoformat()

def source(identifier, title, url, status, notes, limitation):
    return dict(id=identifier, title=title, url=url, evidence_status=status,
                study_numbers=notes, limitation=limitation,
                attributable_summary_cap_words=200)

sources = [
    source('S01', 'Installed Blender 4.4.3 RNA metadata', None,
           'read-only-installed-api-metadata-inspected', [1, 2],
           'Selected property names/enums only. No modifier applied, modeling result tested, preferences changed or live scene edited.'),
    source('S02', 'Marmoset Bake Groups documentation', 'https://docs.marmoset.co/docs/bake-groups/',
           'primary-body-read', [3], 'No Toolbag execution or installation.'),
    source('S03', 'Dmitry Danilenko — Baking and Presenting a Mech in Toolbag',
           'https://marmoset.co/posts/baking-and-presenting-a-mech-in-toolbag/',
           'primary-body-read', [4, 11], 'Interactive model and embedded media not inspected; material trim exercise is original adaptation.'),
    source('S04', 'Roblox Creator Hub — Collisions', 'https://create.roblox.com/docs/workspace/collisions',
           'primary-body-read', [5], 'Mesh-section text retrieved; no current Studio collision implementation tested.'),
    source('S05', 'Valve — Dota 2 item model requirements',
           'https://help.steampowered.com/en/faqs/view/5FB8-4078-8B2A-C52B',
           'primary-body-excerpt-read-direct-page-incomplete', [6],
           'Relevant retrieved excerpt only. Historical Dota workflow is not a Roblox specification.'),
    source('S06', 'Joel Burgess and Nathan Purkeypile — Skyrim modular design account',
           'https://www.gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design',
           'primary-authored-article-body-read', [7, 8], 'Article read; attempted separate GDC PDF could not be downloaded.'),
    source('S07', 'Joanna Wang — Crafting the world of Tsushima',
           'https://blog.playstation.com/2020/07/09/crafting-the-world-of-tsushima/',
           'primary-body-and-one-finished-game-image-inspected', [9, 10],
           'Static composition evidence only; embedded animation and video not watched.'),
    source('S08', 'VFX Apprentice — League of Legends VFX design tips',
           'https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips',
           'primary-instruction-body-read', [12, 13],
           'Embedded videos not watched; prescriptive claims are not treated as universal laws.'),
    source('S09', 'Roblox Creator Hub — Particle emitters',
           'https://create.roblox.com/docs/effects/particle-emitters',
           'primary-body-read-in-first-pass-retained', [13],
           'Previously read evidence reused; no new runtime or Forge export test.'),
    source('S10', 'Sean Marino — How the VALORANT arsenal was built',
           'https://playvalorant.com/en-us/news/dev/how-the-valorant-arsenal-was-built/',
           'primary-body-and-two-concept-images-inspected', [14, 17],
           'Concept sheets, not final gameplay verification; no animation playback or audio audition.'),
    source('S11', 'Jose Estrada — RND VFX Steel Valkyrie, League of Legends',
           'https://joseestrada.artstation.com/projects/8wqwRG',
           'primary-artist-body-read', [15], 'Embedded video not watched; described R&D uses a placeholder character.'),
    source('S12', 'Roblox Creator Hub — Raycasting',
           'https://create.roblox.com/docs/workspace/raycasting',
           'primary-body-read', [16], 'No spatial query or game effect executed.'),
    source('S13', 'Peter Zinda — Ask VALORANT number 6 audio answer',
           'https://playvalorant.com/en-us/news/game-updates/ask-valorant-6/',
           'primary-body-read', [18],
           'Historical 2020 reasoning. No claim about current VALORANT audio configuration; no audio audition.'),
]

images = [
    dict(file='Sources/Tsushima_Featured.jpg', source_id='S07',
         url='https://blog.playstation.com/tachyon/2020/07/200709-GoT-Env-Featured.jpg?crop_strategy=smart&resize=1088%2C612',
         evidence='static-finished-game-image-visually-inspected', study_numbers=[10]),
    dict(file='Sources/VALORANT_Muzzle_Concepts.jpg', source_id='S10',
         url='https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/ada2a310713ce6a63194824e44ec43b30f19d75e-1920x1080.jpg',
         evidence='static-concept-sheet-visually-inspected', study_numbers=[14]),
    dict(file='Sources/VALORANT_Frenzy_Evolution.jpg', source_id='S10',
         url='https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/0ef1d0216def91fbe5c83c4ff4b7303d8bb24a47-1920x1080.jpg',
         evidence='static-concept-sheet-visually-inspected', study_numbers=[],
         observation_location='INDEX.md — What was actually inspected'),
]

unavailable = [
    dict(url='https://docs.blender.org/api/4.4/bpy.types.BevelModifier.html', status='fetch-failed',
         reason='Web request returned 402; used local installed RNA metadata instead.'),
    dict(url='https://www.guerrilla-games.com/read/gpu-based-procedural-placement-in-horizon-zero-dawn',
         status='discovery-only', reason='Abstract discovered; repeated page timeout; no body or PDF inspected.'),
    dict(url='https://www.guerrilla-games.com/read/decima-engine-advances-in-lighting-and-aa',
         status='discovery-only', reason='Abstract discovered; page timeout; no body or PDF inspected.'),
    dict(url='https://media.gdcvault.com/gdc2016/Presentations/Burgess_Joel_Modular%20Level%20Design.pdf',
         status='download-failed', reason='Web fetch too large; direct request 403; primary authored article read instead.'),
    dict(url='https://media.gdcvault.com/gdc2018/presentations/Lyndon_Michael_ZipThwackPing.pdf',
         status='download-failed', reason='Web fetch too large; direct request 403; no slides read.'),
    dict(url='https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf',
         status='redirect-not-pdf', reason='Redirected to a homepage; not saved or counted as read.'),
]

studies = sorted(ROOT.glob('[0-9][0-9] *.md'))
files = []
for f in studies:
    raw = f.read_bytes()
    body = raw.decode('utf-8').split('---', 2)[2]
    files.append(dict(file=f.name, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                      body_words=len(body.split())))

manifest = dict(schema_version=1, updated_utc=NOW, title='Art and World Production — Second Pass',
                root=str(ROOT), date='2026-10-24', study_count=len(studies),
                body_words=sum(f['body_words'] for f in files),
                word_count_method='Whitespace-separated tokens in study Markdown after YAML frontmatter; includes headings/links, excludes index and records.',
                sources=sources, images=images, unavailable_or_discovery_only=unavailable,
                implementation=dict(read_only_blender_api_inspections=1, video_playbacks=0,
                                    audio_auditions=0, modeling_experiments=0, live_game_changes=0,
                                    installations=0), studies=files,
                scope='Research and original production exercises. No claim of full-vault tenfold growth, professional mastery or model-weight training.')

manifest_path = ROOT/'manifest.json'
validation_path = ROOT/'validation.json'
manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
validation_path.write_text('{}\n', encoding='utf-8')

errors, links, metadata = [], [], []
markdowns = sorted(ROOT.glob('*.md'))
for f in markdowns:
    text = f.read_text(encoding='utf-8')
    front = text.split('---', 2)[1] if text.startswith('---\n') else ''
    missing = [key for key in ('title', 'date', 'tags') if not re.search(r'^'+key+r':', front, re.M)]
    if missing: errors.append(dict(file=f.name, issue='missing-metadata', fields=missing))
    if not re.search(r'^Related:', text, re.M): errors.append(dict(file=f.name, issue='missing-Related-links'))
    metadata.append(dict(file=f.name, missing_fields=missing))
    for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)', text):
        if link.startswith(('https://', 'http://', 'mailto:', '#')): continue
        target = (f.parent / unquote(link.split('#')[0])).resolve()
        entry = dict(source=f.name, target=link, exists=target.exists())
        links.append(entry)
        if not target.exists(): errors.append(dict(file=f.name, issue='missing-local-link', target=link))

index = (ROOT/'INDEX.md').read_text(encoding='utf-8')
index_targets = {unquote(x) for x in re.findall(r'\[[^\]]*\]\(([^)]+)\)', index)}
unindexed = [f.name for f in studies if f.name not in index_targets]
if unindexed: errors.append(dict(issue='unindexed-studies', files=unindexed))
short = [f['file'] for f in files if f['body_words'] < 650]
if short: errors.append(dict(issue='under-word-target', files=short))

validation = dict(updated_utc=NOW, status='passed' if not errors else 'failed',
                  study_count=len(studies), markdown_count=len(markdowns), body_words=manifest['body_words'],
                  min_study_words=min(f['body_words'] for f in files), max_study_words=max(f['body_words'] for f in files),
                  required_metadata=['title', 'tags', 'date'], related_links_required=True,
                  local_links_checked=len(links), broken_local_links=sum(not x['exists'] for x in links),
                  all_studies_reachable_from_index=not unindexed, errors=errors,
                  scope='Filesystem existence, metadata, word counts and direct index reachability. Does not verify live runtime or external URL availability.')
validation_path.write_text(json.dumps(validation, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')

artifacts = []
for f in sorted(ROOT.rglob('*')):
    if not f.is_file() or f.name=='manifest.json': continue
    raw = f.read_bytes()
    artifacts.append(dict(file=f.relative_to(ROOT).as_posix(), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest()))
manifest['artifacts'] = artifacts
manifest['image_bytes'] = sum((ROOT/x['file']).stat().st_size for x in images)
manifest['validation_status'] = validation['status']
manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
print(json.dumps(validation, indent=2))
