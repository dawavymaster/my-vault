from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import unquote, urlparse
import json
import re

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = ROOT.parent.parent
urls = {
    'water-footstep': ('https://blasart.artstation.com/projects/klJ3Dd', 'Martin Blasina', 'Creator text identifies mesh particles for surface, waves, drops and ring. Used only to separate layer functions; not cited as a non-mesh Roblox implementation.'),
    'storm-totem': ('https://joseestrada.artstation.com/projects/w6yvgY', 'Jose Estrada', 'Creator text identifies Unreal Niagara, a water splash mesh, opacity breakup, foam, a torus ripple and residual-electricity sprites. No shader graph or visual media was inspected.'),
    'shield-performance': ('https://tyunev_vadim.artstation.com/projects/BXAwar', 'Tyunev Vadim', 'Creator describes effortful defensive acting, texture animation, sphere-flow experimentation and timing iteration. This supports coordination questions, not a Roblox renderer claim.'),
    'comet-development': ('https://realtimevfx.com/t/yoli-sketch-38/14796', 'yoli', 'Creator posts document an ununified ribbon, a twisting accent with axis limitations and projectile setup uncertainty. Other commenters are not treated as evidence of the creator implementation.'),
    'poison-combo': ('https://jacobstenberg.artstation.com/projects/9ergnQ', 'Jacob Stenberg', 'Creator describes a three-hit poison combo, final fan-of-knives beat and reuse of a master material across elemental variations. Text does not establish shader parameters.'),
    'teleport-endpoints': ('https://blasart.artstation.com/projects/3q2V1o', 'Martin Blasina', 'Creator distinguishes attached electrical emission, detached residual particles, start/end effects and channel-packed artwork in Unreal. No direct Roblox channel-selection or dissolve equivalence is claimed.'),
    'winter-hierarchy': ('https://s3pirion.artstation.com/projects/ZGzJZ8', 'Ben Platnick', 'Creator describes winter-reference research, large softly falling snowflakes, color variants and performance-conscious design intent for Team Fortress 2. No measured Roblox performance is implied.'),
    'atmosphere': ('https://create.roblox.com/docs/environment/atmosphere', 'Roblox', 'Official guide places Atmosphere in Lighting and describes density, haze, color and visibility controls. Used to separate environmental mood from local particle art.'),
    'global-wind': ('https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Workspace.yaml', 'Roblox', 'Official API source describes GlobalWind as direction and strength affecting terrain grass, dynamic clouds and particles. It is a shared environment property, not a private local-gust mechanism.'),
    'particle-wind': ('https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml', 'Roblox', 'Official API source requires positive Drag for WindAffectsDrag. This URL is reused if already present in the first pass, not counted as a new source merely because it is cited again.'),
}

now = datetime.now(timezone.utc).isoformat()
old_text = '\n'.join(p.read_text(encoding='utf-8-sig') for p in CAMPAIGN.rglob('*') if p.is_file() and p.suffix in ('.md', '.json') and 'Expansion 02' not in p.parts)
receipts = []
for key, (url, creator, note) in urls.items():
    receipts.append({'id':key, 'url':url, 'author_or_publisher':creator, 'evidence':'primary source text read through web search/open', 'reviewed_utc_date':'2026-10-17', 'retained_evidence':note, 'image_review':False, 'video_review':False, 'audio_review':False, 'implementation_tested':False, 'url_not_present_in_first_pass_text':url not in old_text})

def body_words(text):
    text = re.sub(r'^---\s*\n.*?\n---\s*\n', '', text, flags=re.S)
    text = re.split(r'^## Related\s*$', text, flags=re.M)[0]
    text = re.sub(r'^#{1,6}[^\n]*$', '', text, flags=re.M)
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    text = re.sub(r'https?://\S+', '', text)
    return len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b", text))

notes, links, errors = [], [], []
link_pattern = re.compile(r'\[([^\]]+)\]\(([^\)]+)\)')
for p in sorted(ROOT.glob('*.md')):
    raw = p.read_text(encoding='utf-8')
    fm = re.match(r'^---\s*\n(.*?)\n---', raw, flags=re.S)
    required = ['title:', 'tags:', 'date:', 'status:', 'implementation:', 'evidence:']
    missing = [key for key in required if not fm or key not in fm.group(1)]
    if missing:
        errors.append({'file':p.name, 'missing_metadata':missing})
    outgoing = []
    for label, target in link_pattern.findall(raw):
        if urlparse(target).scheme:
            continue
        target = unquote(target.split('#',1)[0])
        if not target:
            continue
        resolved = (p.parent / target).resolve()
        # Generated files below are valid pending targets during this build.
        pending = {'source-receipts.json', 'design-recipes-manifest.json', 'design-recipes-validation.json'}
        exists = resolved.exists() or (resolved.parent == ROOT/'Records' and resolved.name in pending)
        record = {'source':p.name, 'label':label, 'target':target, 'exists':exists}
        links.append(record)
        if not exists:
            errors.append(record)
        if resolved.suffix == '.md':
            outgoing.append(str(resolved))
    if p.name != 'INDEX.md':
        notes.append({'path':p.name, 'body_words':body_words(raw), 'outgoing_note_links':len(set(outgoing)), 'sources':sorted(set(re.findall(r'https?://[^\s)]+',raw)))})

manifest = {
    'created_utc':now,
    'local_date':'2026-10-16',
    'scope':'Expansion 02 Design Recipes only',
    'recipe_notes':len(notes),
    'body_words_total':sum(n['body_words'] for n in notes),
    'word_count_method':'Regex words excluding YAML, headings, URL targets, naked URLs and the entire Related section. Includes table text, inline citation labels and authoring prompts. Index, records and source receipts excluded.',
    'notes':notes,
    'unique_primary_urls':len(urls),
    'primary_urls_not_present_in_first_pass_text':sum(x['url_not_present_in_first_pass_text'] for x in receipts),
    'new_primary_topic_sources_excluding_reused_particle_api':9,
    'source_novelty_note':'Exact URL novelty is checked against first-pass Markdown and JSON. ParticleEmitter is an already researched API family, so its raw source URL is not presented as a tenth new research topic. Nine other primary sources add new topic evidence.',
    'evidence_scope':{'primary_source_text_review':True,'visual_source_review':False,'video_review':False,'audio_review':False,'prototype_implementation':False,'profiling':False},
    'protections':['approved locomotion unchanged','Theme089 and Inked Steel unchanged','G-only control denial preserved','no live-game changes','no unrequested installations or asset packs','E-RIDE excluded','current sixty not expanded'],
    'limitations':['Recipes are original proposals, not engine-tested effects.','Linked old hero tables may contain obsolete controls and mechanics; current implementation remains authoritative.','Non-mesh strips and sprites are not claimed to be true volume, scene-color refraction or per-pixel avatar dissolution.','Source artwork and textures were not downloaded or granted production reuse rights.'],
}
validation = {'created_utc':now,'metadata_checked':7,'local_links_checked':len(links),'broken_local_links':sum(not x['exists'] for x in links),'errors':errors,'recipe_body_word_requirement':5500,'word_requirement_pass':manifest['body_words_total']>=5500,'minimum_outgoing_note_links_per_recipe':min(n['outgoing_note_links'] for n in notes),'links':links}
(ROOT/'Records/source-receipts.json').write_text(json.dumps({'created_utc':now,'receipts':receipts,'access_notes':['Main ArtStation artwork routes for some creators returned sign-in shell pages. Author-owned portfolio routes were used for complete text. No login, bypass or media review was performed.']},indent=2,ensure_ascii=False),encoding='utf-8')
(ROOT/'Records/design-recipes-manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
(ROOT/'Records/design-recipes-validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'recipes':len(notes),'body_words':manifest['body_words_total'],'per_note':[(n['path'],n['body_words']) for n in notes],'primary_urls':len(urls),'new_vs_first_pass':manifest['primary_urls_not_present_in_first_pass_text'],'local_links':len(links),'errors':errors,'min_note_links':validation['minimum_outgoing_note_links_per_recipe']},indent=2,ensure_ascii=False))
