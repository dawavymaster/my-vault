from pathlib import Path
import json,re
R=Path(__file__).parent;Q=R.parent
media={x['id']:x for x in json.loads((R/'ui_media_manifest.json').read_text())}
def count(s):
 s=re.sub(r'^#+.*$','',s,flags=re.M)
 s=re.sub(r'!?\[([^\]]*)\]\([^)]*\)',r'\1',s)
 return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",s))
out=[]
for batch in sorted(R.glob('ui_batch_*.txt')):
 pieces=re.split(r'^@@(R\d+)\s*$',batch.read_text(encoding='utf-8'),flags=re.M)
 for ident,body in zip(pieces[1::2],pieces[2::2]):
  m=media[ident];body=body.strip();words=count(body)
  fname=ident+' '+m['title']+'.md'
  header=f"---\ntitle: {m['title']}\ntags: [research, reference, ui, figma]\ndate: 2026-10-14\nreference_id: {ident}\n---\n# {m['title']}\n\n"
  info=f"Reference image: **{m['width']} × {m['height']} pixels**. [Original image](../{m['file']}) · [Coordinate review grid](../Media/{ident}/coordinate_grid.jpg). Creator/source: {m['creator']}. [Source context]({m['source_page']}). Source page/screenshot date: {m['source_page_updated']}.\n\n"
  scope='Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.\n\n'
  image=f"![{m['title']}](../{m['file']})\n\n"
  footer='\n\nRelated: [Reference index](../Reference%20index.md), [UI creation](../Workflows/UI%20creation%20and%20Figma.md).\n'
  (Q/'References'/fname).write_text(header+info+scope+image+body+footer,encoding='utf-8')
  m['review']='Static image visually inspected by root; proposed interactions are untested'
  out.append({'id':ident,'title':m['title'],'file':fname,'substantive_words':words,'source_page':m['source_page'],'evidence':m['file'],'resolution':[m['width'],m['height']],'review_scope':m['review'],'minimum_pass':words>=900})
(Q/'References/R076-R100 manifest.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
(R/'ui_media_manifest.json').write_text(json.dumps(list(media.values()),indent=2),encoding='utf-8')
print(json.dumps([{'id':x['id'],'words':x['substantive_words'],'pass':x['minimum_pass']} for x in out]))
