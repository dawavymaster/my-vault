from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
import urllib.request,json,hashlib,concurrent.futures,shutil
R=Path(__file__).parent;Q=R.parent;V=Q.parents[1]
inventory={x['creator']:x for x in json.loads((R/'ui_source_inventory.json').read_text())}
specs=[
 (76,'Daily rewards hierarchy','owner','ref-daily-rewards.webp'),
 (77,'Hexagon navigation language','owner','ref-bottom-menu-hexagons.webp'),
 (78,'Crate shop comparison','owner','ref-shop-crates.webp'),
 (79,'Ability key hierarchy','owner','ref-ability-keys.png'),
 (80,'Slanted health meter geometry','owner','owner-health-fill-20261011.png'),
 (81,'Hero rarity card','owner','owner-73.webp'),
 (82,'Hero selection density','owner','current-2026-10-12/heroes.png'),
 (83,'Shop action semantics','owner','current-2026-10-12/shop.png'),
 (84,'Quest progress and claiming','owner','current-2026-10-12/quests-daily.png'),
 (85,'Settings interaction clarity','owner','current-2026-10-12/settings.png'),
 (86,'SCP interface discipline','koda',0),(87,'Anime unit inventory','koda',6),
 (88,'Brewing recipe layout','koda',10),(89,'Gamepass comparison','koda',11),
 (90,'Daily shop merchandise','candy',4),(91,'Case selection','candy',5),
 (92,'Item inspection','candy',7),(93,'Character selection','candy',40),
 (94,'Emote wheel','candy',41),(95,'Bloxburg desktop concept','snow',4),
 (96,'Bloxburg mobile concept','snow',5),(97,'Trading interface','snow',9),
 (98,'Emergency Response interface','chenami',32),(99,'Mad City interface','chenami',104),
 (100,'RoVille interface','chenami',15)]

def get(spec):
 n,title,creator,key=spec;ident=f'R{n:03d}';folder=Q/'Media'/ident;folder.mkdir(parents=True,exist_ok=True)
 if creator=='owner':
  src=V/'11 UI and UX/SMASH UI/refs'/key;dest=folder/('reference'+src.suffix);shutil.copy2(src,dest)
  url='owner-supplied or project screenshot';page='../../../UI/INDEX.md';updated='2026-10-10 to 2026-10-12'
 else:
  s=inventory[creator];a=s['images'][key];url=a['url'];url='https:'+url if url.startswith('//') else url
  dest=folder/('reference'+Path(url).suffix)
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as req: dest.write_bytes(req.read())
  page=s['source'];updated=s['updated']
 im=Image.open(dest);width,height=im.size
 thumb=im.convert('RGB');thumb.thumbnail((960,600));thumb.save(folder/'preview.jpg',quality=90)
 # Grid preserves the original image; it is a separate review aid for rough coordinate estimates.
 grid=im.convert('RGB');draw=ImageDraw.Draw(grid)
 for x in range(0,width,100):draw.line((x,0,x,height),fill=(180,90,180),width=1);draw.text((x+2,2),str(x),fill='white',stroke_width=1,stroke_fill='black')
 for y in range(0,height,100):draw.line((0,y,width,y),fill=(180,90,180),width=1);draw.text((2,y+2),str(y),fill='white',stroke_width=1,stroke_fill='black')
 grid.save(folder/'coordinate_grid.jpg',quality=90)
 return {'id':ident,'title':title,'creator':creator,'source_page':page,'image_url':url,'source_page_updated':updated,'width':width,'height':height,'file':str(dest.relative_to(Q)).replace('\\','/'),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'review':'pending visual inspection'}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:out=list(ex.map(get,specs))
(R/'ui_media_manifest.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps([{k:x[k] for k in ['id','title','width','height']} for x in out]))
