from pathlib import Path
import subprocess,json,re,concurrent.futures,sys
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg
ROOT=Path(__file__).resolve().parent.parent
MEDIA=json.loads((ROOT/'Records/media.json').read_text(encoding='utf8'))['items']
FF=imageio_ffmpeg.get_ffmpeg_exe()
FONT=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
OVERVIEW={
 '7CH782gvC_g':[0,8,16,24,32,40,48,56,64,72,88,104],
 'Z8SpUUu-C88':[10,45,90,135,180,225,270,315,360,405,450,510],
 '6xcXMVR5oOA':[0,3,6,9,12,15,18,21,24,27,30,36],
 'zbBtzBd9Eg4':[0,9,18,27,36,45,54,63,72,81,90,99],
 'lUNB-CH2gOQ':[0,9,18,27,36,45,54,63,72,81,90,108],
 'z1w7HyrEL40':[0,4,8,12,16,20,24,28,32,36,40,44],
 'aJjy6jFzNrs':[0,5,10,15,20,25,30,35,40,45,50,60]}
def sample(args):
 row,t=args;folder=ROOT/'Media'/row['id']/'Frames';folder.mkdir(parents=True,exist_ok=True)
 out=folder/f'{t:08.3f}.jpg'
 run=subprocess.run([FF,'-hide_banner','-loglevel','info','-ss',str(t),'-copyts','-i',row['path'],'-frames:v','1','-vf','showinfo,scale=960:-2','-q:v','2','-y',str(out)],capture_output=True,text=True,encoding='utf8',errors='replace')
 match=re.search(r'\bn:\s*0\s+pts:.*?pts_time:([0-9.]+)',run.stderr)
 return {'sourceID':row['id'],'requestedSeconds':t,'decodedPTSSeconds':float(match.group(1)) if match else None,'path':str(out),'exitCode':run.returncode}
def sheet(i,frames,name):
 canvas=Image.new('RGB',(1440,((len(frames)+2)//3)*294),(20,20,20));draw=ImageDraw.Draw(canvas)
 for n,f in enumerate(frames):
  im=Image.open(f['path']);im.thumbnail((480,270));x=(n%3)*480;y=(n//3)*294
  canvas.paste(im,(x,y));draw.text((x+8,y+270),f"{i} {f['decodedPTSSeconds']:.3f}s",font=FONT,fill='white')
 out=ROOT/'Media'/i/'Frames'/(name+'.jpg');canvas.save(out,quality=92);return str(out)
if __name__=='__main__':
 mode=sys.argv[1] if len(sys.argv)>1 else 'overview'
 specs=[{'sourceID':i,'name':'overview','times':ts} for i,ts in OVERVIEW.items()] if mode=='overview' else json.loads((ROOT/'Records/dense-plan.json').read_text())
 lookup={r['id']:r for r in MEDIA}
 frames=[];sheets=[]
 for s in specs:
  with concurrent.futures.ThreadPoolExecutor(6) as pool: fs=list(pool.map(sample,[(lookup[s['sourceID']],t) for t in s['times']]))
  frames.extend(fs);sheets.append({'sourceID':s['sourceID'],'name':s['name'],'path':sheet(s['sourceID'],fs,s['name'])})
 result={'frames':frames,'sheets':sheets,'continuousViewing':False,'audioReviewed':False,'label':'Sampled still images; exact decoded PTS retained. No continuous playback.'}
 (ROOT/'Records'/(mode+'-samples.json')).write_text(json.dumps(result,indent=2),encoding='utf8')
 print(json.dumps({'frames':len(frames),'errors':[f for f in frames if f['exitCode'] or f['decodedPTSSeconds'] is None],'sheets':sheets},indent=2))

