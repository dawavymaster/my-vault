"""Local validation only. Does not access Roblox, Blender, or the network."""
from pathlib import Path
from urllib.parse import unquote
from datetime import datetime, timezone
import re
import json
import yaml

ROOT = Path(__file__).resolve().parent.parent
rows = []
errors = []
sources = set()
for path in sorted(ROOT.glob('[0-9][0-9] *.md')):
    text = path.read_text(encoding='utf-8')
    parts = text.split('---', 2)
    metadata = yaml.safe_load(parts[1])
    body = parts[2].split('## Related')[0]
    body = re.sub(r'^#+.*$', '', body, flags=re.M)
    body = re.sub(r'```.*?```', '', body, flags=re.S)
    body = re.sub(r'\[([^\]]+)\]\\?\([^)]*\)', r'\1', body)
    body = re.sub(r'https?://\S+', '', body)
    words = len(re.findall(r"[A-Za-z0-9]+(?:['’\-][A-Za-z0-9]+)*", body))
    links = re.findall(r'\]\(([^)]+)\)', text)
    local = [u for u in links if '://' not in u]
    remote = [u for u in links if u.startswith('https://')]
    sources.update(remote)
    for target in local:
        resolved = (path.parent / unquote(target.split('#')[0])).resolve()
        if not resolved.exists():
            errors.append({'file': path.name, 'missingTarget': target})
    if words < 700:
        errors.append({'file': path.name, 'bodyWordsBelow700': words})
    if metadata.get('implementation') is not False:
        errors.append({'file': path.name, 'implementationMustBeFalse': True})
    if not all(key in metadata for key in ['title', 'date', 'tags', 'status']):
        errors.append({'file': path.name, 'metadataIncomplete': True})
    rows.append({'file': path.name, 'bodyWords': words, 'localLinkCount': len(local),
                 'sourceURLs': remote, 'implementation': False})

for path in [ROOT/'INDEX.md', ROOT/'Records'/'Source review.md']:
    if not path.exists():
        errors.append({'missingFile': str(path)})
        continue
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        if '://' not in target and not (path.parent/unquote(target.split('#')[0])).resolve().exists():
            errors.append({'file': path.name, 'missingTarget': target})

source_receipts = json.loads((ROOT/'Records'/'source-review.json').read_text(encoding='utf-8'))
report = {
    'track': 'Animation Research', 'date': '2026-10-17',
    'validatedUTC': datetime.now(timezone.utc).isoformat(),
    'studyCount': len(rows), 'bodyWords': sum(r['bodyWords'] for r in rows),
    'minimumStudyWords': min(r['bodyWords'] for r in rows),
    'wordCountMethod': 'Exclude YAML, headings, Related sections, fenced code, and link URL destinations; retain meaningful citation labels and prose.',
    'studyLocalLinks': sum(r['localLinkCount'] for r in rows),
    'distinctCitedURLs': len(sources), 'sourceURLs': sorted(sources),
    'devForumTopicsOpenedAndEvaluated': len(source_receipts['devForumTopics']),
    'evidence': {'primaryDocumentationReviewed': True, 'devForumPublicJSONRead': True,
                 'imagesInspected': 0, 'continuousVideosViewed': 0, 'audioReviewed': 0,
                 'runtimeTestsPerformed': 0, 'blenderTestsPerformed': 0,
                 'liveGameChanges': 0, 'installations': 0, 'largeMediaDownloads': 0},
    'scope': 'New written technical studies and proposed production protocols; no implementation certification.',
    'protectedRules': ['Loco190 locomotion preserved', 'Theme089/Inked Steel preserved', 'G-only opponent control denial', 'E-RIDE excluded'],
    'remainingGaps': ['Runtime implementation and multiplayer playback are untested.',
                      'No animation clips or reference footage were played during this track.',
                      'Third-party rig/exporter compatibility is author-documented, not installation-tested.',
                      'Blender current English manual direct retrieval was unavailable; search-returned official manual text and developer release notes were reviewed with versions labeled.',
                      'Global vault integration belongs to the parent agent.'],
    'notes': rows, 'validationErrors': errors,
}
(ROOT/'manifest.json').write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
(ROOT/'Records'/'validation.json').write_text(json.dumps({'validatedUTC':report['validatedUTC'], 'errors':errors, 'studyCount':len(rows), 'bodyWords':report['bodyWords'], 'minimumStudyWords':report['minimumStudyWords']},indent=2)+'\n', encoding='utf-8')
print(json.dumps({k:report[k] for k in ['studyCount','bodyWords','minimumStudyWords','studyLocalLinks','distinctCitedURLs','devForumTopicsOpenedAndEvaluated','validationErrors']},indent=2))
raise SystemExit(bool(errors))
