from pathlib import Path
import json, re, hashlib

Q = Path(__file__).resolve().parents[1]
p = Q/'Records/characters_131_140_manifest.json'
items = json.loads(p.read_text(encoding='utf-8'))
gaps = {
    'Thragg': 'Full comic issues and television performances were not reviewed; selected costume continuity and feat limits remain a future study decision.',
    'Trump': 'A fictional arena characterization is not evidence about the real person. Legacy arena details and current long-ultimate behavior were not verified.',
    'Ultron': 'The chosen body and continuity remain open. Some official Marvel reading-list material was available through indexed extracts rather than direct page access.',
    'Vegeta': 'The chosen transformation and translation edition must be fixed before a detailed scene study; official machine-translated pages do not establish exact English dialogue.',
    'Venom': 'A host and era must be selected before applying weaknesses or personality details. Full comic runs and the film were not reviewed.',
    'Walter White': 'Specific episode performance and shot timing remain study targets; no complete episode was reviewed.',
    'Wolverine': 'Legacy C/G/special descriptions and the selected costume need confirmation from current project evidence.',
    'Wonder Woman': 'The selected origin, costume era and currently implemented equipment need confirmation; incompatible origin accounts are not merged.',
    'Yoda': 'Exact film shots and small-rig contact solutions remain future visual and runtime checks; no complete film was reviewed.',
    'Zeus': 'Legacy X/C/V/special descriptions remain unknown. Mythological sources vary and the note does not claim exhaustive ancient-text coverage.'
}
for x in items:
    note = Q/x['file']
    s = note.read_text(encoding='utf-8')
    body = re.sub(r'^---\s*\n.*?\n---\s*\n', '', s, flags=re.S)
    body = re.sub(r'^#{1,6} .*|^Related:.*', '', body, flags=re.M)
    body = re.sub(r'!\[[^\]]*\]\([^\n]*?\)', '', body)
    body = re.sub(r'\[([^\]]+)\]\([^\n]*?\)', r'\1', body)
    x['substantive_words'] = len(re.findall(r"[A-Za-z0-9]+(?:['’\-][A-Za-z0-9]+)*", body))
    x['sha256'] = hashlib.sha256(note.read_bytes()).hexdigest()
    x['count_method'] = 'Original prose excluding metadata, headings, Related line, and link destinations; short source labels retained.'
    x['coverage_gaps'] = [gaps[x['name']], 'Current Studio implementation was not inspected or changed. Original production proposals remain untested.']
    x['source_classification'] = 'Publisher, rights-holder, creator or institutional text; Zeus additionally uses a scholarly mythology collection and a translated ancient primary text.'
p.write_text(json.dumps(items, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print('Updated root character manifest:', len(items), 'files;', sum(x['substantive_words'] for x in items), 'words; minimum', min(x['substantive_words'] for x in items))
