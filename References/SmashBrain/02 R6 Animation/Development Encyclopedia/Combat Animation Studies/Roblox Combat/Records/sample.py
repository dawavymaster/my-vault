from pathlib import Path
import subprocess, json, re, concurrent.futures
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg
ROOT=Path(__file__).resolve().parent.parent
MEDIA=json.loads((ROOT/'Records'/'media.json').read_text(encoding='utf8'))
FF=imageio_ffmpeg.get_ffmpeg_exe()
FONT=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
TIMES={'TTN-C_7ErSY':[0,4,8,12,16,20,24,28,32,36,44,52],
       '4K-BY1Vl9Xg':[0,6,12,18,24,30,36,42,48,54,62,70],
       'Wyl-pmhM55I':[0,1,2,3,4,5,6,7,8,9,10,12],
       '1JEQCHBOfXo':[0,2,4,6,8,10,12,14,16,18,22,26]}
def sample(args):
    row,t=args;folder=ROOT/'Frames'/row['id'];folder.mkdir(parents=True,exist_ok=True)
    out=folder/f'{t:08.3f}.jpg'
    run=subprocess.run([FF,'-hide_banner','-loglevel','info','-ss',str(t),'-copyts','-i',row['path'],'-frames:v','1','-vf','showinfo,scale=960:-2','-q:v','2','-y',str(out)],capture_output=True,text=True,encoding='utf8',errors='replace')
    match=re.search(r'\bn:\s*0\s+pts:.*?pts_time:([0-9.]+)',run.stderr)
    return {'sourceID':row['id'],'requestedSeconds':t,'decodedPTSSeconds':float(match.group(1)) if match else None,'path':str(out),'exitCode':run.returncode}
def sheet(i,frames,name):
    canvas=Image.new('RGB',(1440,((len(frames)+2)//3)*294),(20,20,20));draw=ImageDraw.Draw(canvas)
    for n,f in enumerate(frames):
        im=Image.open(f['path']);im.thumbnail((480,270));x=(n%3)*480;y=(n//3)*294
        canvas.paste(im,(x,y));draw.text((x+8,y+270),f"{i}  {f['requestedSeconds']:.3f}s",font=FONT,fill='white')
    out=ROOT/'Frames'/i/name;canvas.save(out,quality=92);return str(out)
jobs=[(row,t) for row in MEDIA for t in TIMES[row['id']]]
with concurrent.futures.ThreadPoolExecutor(6) as pool: frames=list(pool.map(sample,jobs))
sheets=[]
for row in MEDIA:
    fs=[f for f in frames if f['sourceID']==row['id']]
    sheets.append({'sourceID':row['id'],'path':sheet(row['id'],fs,'overview.jpg')})
(ROOT/'Records'/'samples.json').write_text(json.dumps({'frames':frames,'sheets':sheets,'continuousViewing':False,'audioReviewed':False,'interpretation':'Requested source timestamps and decoded frame PTS; contact sheets are sampled visual evidence, not continuous playback.'},indent=2),encoding='utf8')
print(json.dumps({'frames':len(frames),'errors':[f for f in frames if f['exitCode']],'sheets':sheets},indent=2))
