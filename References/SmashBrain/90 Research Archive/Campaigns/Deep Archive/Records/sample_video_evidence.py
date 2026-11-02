from pathlib import Path
import subprocess,json,sys
from PIL import Image,ImageDraw
import imageio_ffmpeg
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parents[1]; M=A/'Media/Tutorials'; O=A/'Media/Review sheets'; O.mkdir(parents=True,exist_ok=True)
ids=sys.argv[1:] or ['TTN-C_7ErSY','gu53N1UV_a8','Fl772eoQ4aY','AJ5K1mJXAOE','DgZ_UV-xAZw','RZqg9_snViY']
records=[]
for ident in ids:
    data=json.loads((M/(ident+'.source.json')).read_text(encoding='utf-8'))
    duration=data['duration']; times=[round(duration*x/10,2) for x in range(1,10)]
    sheet=Image.new('RGB',(1200,3*250+66),(16,19,26)); d=ImageDraw.Draw(sheet)
    d.text((12,12),data['title'][:155],fill='white');d.text((12,34),'Sampled frames only | '+ident+' | not full playback',fill=(170,180,195))
    for i,t in enumerate(times):
        p=O/(ident+'-'+str(i)+'.jpg')
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y','-ss',str(t),'-i',str(M/(ident+'.mp4')),'-frames:v','1','-vf','scale=400:225:force_original_aspect_ratio=decrease','-q:v','3',str(p)],check=True)
        im=Image.open(p).convert('RGB'); x=(i%3)*400;y=66+(i//3)*250
        sheet.paste(im,(x+(400-im.width)//2,y));d.text((x+8,y+228),f'{int(t//60):02d}:{t%60:05.2f}',fill='white')
    dest=O/(ident+'-sheet.jpg');sheet.save(dest,quality=91)
    records.append({'id':ident,'title':data['title'],'source_url':data['source_url'],'timestamps_seconds':times,'sheet':str(dest.relative_to(A)).replace('\\','/'),'method':'FFmpeg single frames at 10-90 percent duration. Contact-sheet inspection does not establish continuous timing, sound, hitboxes, or network behavior.'})
    print(dest,flush=True)
(A/'Records/visual_sample_manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
