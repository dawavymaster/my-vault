from pathlib import Path
import json,hashlib,shutil,re,subprocess,imageio_ffmpeg
from PIL import Image,ImageDraw
A=Path(__file__).resolve().parents[1];O=A/'Media/TikTok';O.mkdir(exist_ok=True)
catalog=json.loads((A/'Records/tiktok_authenticated_candidates.json').read_text())
lookup={x['video_id']:x for x in catalog['items']}
mapping=[('7679473346433584392','Download (2).mp4'),('7578216021832568095','Download (3).mp4'),('7689503598283099422','Download (4).mp4'),('7679364442194234646','Download (5).mp4')]
records=[]
for ident,name in mapping:
 src=Path(r'C:/Users/hayks/Downloads')/name;dest=O/(ident+'.mp4')
 assert src.stat().st_size>1024 and b'ftyp' in src.read_bytes()[:64],name+' is not a valid media download'
 if not dest.exists():shutil.copy2(src,dest)
 probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(dest)],capture_output=True,text=True,encoding='utf-8',errors='replace')
 m=re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)',probe.stderr);assert m
 h,mi,se=map(float,m.groups());duration=h*3600+mi*60+se
 rec=dict(lookup[ident],duration=duration,bytes=dest.stat().st_size,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),downloaded=True,download_method='TikTok video context menu: Download video',path='Media/TikTok/'+dest.name)
 times=[round(duration*x/7,2) for x in range(1,7)]
 sheet=Image.new('RGB',(1200,550),(15,19,26));d=ImageDraw.Draw(sheet)
 d.text((12,8),rec['label']+' | @'+rec['publisher_handle'],fill='white');d.text((12,28),'Six sampled frames; not full continuous playback analysis.',fill=(170,180,190))
 for i,t in enumerate(times):
  frame=O/(ident+'-'+str(i)+'.jpg')
  subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y','-ss',str(t),'-i',str(dest),'-frames:v','1','-vf','scale=400:225:force_original_aspect_ratio=decrease','-q:v','3',str(frame)],check=True)
  im=Image.open(frame).convert('RGB');x=i%3*400;y=50+i//3*250;sheet.paste(im,(x+(400-im.width)//2,y));d.text((x+8,y+228),f'{t:.2f}s',fill='white')
 sheet.save(O/(ident+'-sheet.jpg'),quality=93)
 rec['sample_timestamps_seconds']=times;rec['sheet']='Media/TikTok/'+ident+'-sheet.jpg'
 (O/(ident+'.source.json')).write_text(json.dumps(rec,indent=2),encoding='utf-8');records.append(rec)
 lookup[ident].update(downloaded=True,local_path=rec['path'])
 print(ident,rec['bytes'],duration,flush=True)
catalog['items']=list(lookup.values());(A/'Records/tiktok_authenticated_candidates.json').write_text(json.dumps(catalog,indent=2),encoding='utf-8')
(A/'Records/tiktok_download_manifest.json').write_text(json.dumps({'date_local':'2026-10-14','complete':records,'failed':[{'id':'7690294293059161357','reason':'Native download returned empty Download.json; not counted as media.'},{'id':'7685500646224678157','reason':'Native download returned empty Download (1).json; not counted as media.'}],'scope':'Local research copies; no license to reuse source assets implied.'},indent=2),encoding='utf-8')
