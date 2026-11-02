from pathlib import Path
import json, hashlib, re, datetime

Q = Path(__file__).resolve().parents[1]
roster = json.loads((Q/'Records/roster.json').read_text(encoding='utf-8'))
names = ['characters_000_046_manifest.json', 'characters_047_093_manifest.json',
         'characters_94_130_manifest.json', 'characters_131_140_manifest.json']
combined, errors = [], []
for filename in names:
    raw = json.loads((Q/'Records'/filename).read_text(encoding='utf-8-sig'))
    entries = raw['items'] if isinstance(raw, dict) else raw
    for item in entries:
        index = item['roster_index']
        name = item['name']
        note = Q/'Characters'/(name+'.md')
        if name != roster[index]['name']:
            errors.append({'name': name, 'error': 'Roster index mismatch'})
        if not note.exists():
            errors.append({'name': name, 'error': 'Missing dossier'})
            continue
        digest = hashlib.sha256(note.read_bytes()).hexdigest()
        if item.get('sha256') and item['sha256'] != digest:
            errors.append({'name': name, 'error': 'Recorded hash mismatch'})
        text = note.read_text(encoding='utf-8-sig')
        urls = sorted(set(re.findall(r'\]\((https?://[^\s)]+)\)', text)))
        count = (item.get('substantive_body_words') or item.get('body_words') or item.get('substantive_words')
                 or item.get('original_direction_words') or item.get('words'))
        combined.append({
            'roster_index': index, 'name': name,
            'file': str(note.relative_to(Q)).replace('\\', '/'),
            'sha256': digest, 'source_urls_in_note': urls,
            'lane_manifest': 'Records/'+filename,
            'lane_word_count': count,
            'lane_count_method': item.get('count_method', 'See the lane manifest; counts differ in treatment of factual-context paragraphs and source labels.'),
            'coverage_gaps': item.get('coverage_gaps') or item.get('source_gaps', []),
            'review_scope': item.get('review_scope') or item.get('coverage')
        })
combined.sort(key=lambda x: x['roster_index'])
indices = [x['roster_index'] for x in combined]
if indices != list(range(141)):
    errors.append({'error': 'Expected exactly one manifest entry for each roster index 0–140', 'count': len(indices)})
if len(list((Q/'Characters').glob('*.md'))) != 141:
    errors.append({'error': 'Character directory must contain exactly 141 dossiers'})
record = {'checked_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'character_count': len(combined), 'errors': errors, 'characters': combined}
(Q/'Records/combined_character_manifest.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'character_count': len(combined), 'errors': errors}, ensure_ascii=False, indent=2))
assert not errors
