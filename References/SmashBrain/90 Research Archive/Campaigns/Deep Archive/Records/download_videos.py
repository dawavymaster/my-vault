from pathlib import Path
import json,sys,hashlib,concurrent.futures,yt_dlp,imageio_ffmpeg,threading
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parents[1];R=A/'Records';O=A/'Media/Tutorials';O.mkdir(parents=True,exist_ok=True)
source=Path(sys.argv[1]) if len(sys.argv)>1 else R/'animation_media_candidates.json'
raw=json.loads(source.read_text(encoding='utf-8'));items=raw if isinstance(raw,list) else raw.get('candidates',raw.get('videos',raw.get('items',[])))
lock=threading.Lock()
class Quiet:
    def __init__(self):self.messages=[]
    def debug(self,msg):pass
    def warning(self,msg):self.messages.append(str(msg))
    def error(self,msg):self.messages.append(str(msg))
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4*1024*1024),b''):h.update(b)
    return h.hexdigest()
def get(x):
    url=x.get('url') or x.get('source_url') or x.get('webpage_url');ident=x.get('youtube_id') or x.get('video_id') or x.get('id')
    if not ident and url and 'watch?v=' in url:ident=url.split('watch?v=')[-1].split('&')[0]
    if not url or not ('youtu' in url):return {'status':'not_video_url','candidate':x}
    rec={'candidate':x,'source_url':url}
    if ident and (O/(ident+'.source.json')).exists():
        old=json.loads((O/(ident+'.source.json')).read_text(encoding='utf-8'))
        if old.get('status')=='complete' and (A/old['path']).exists():return old
    try:
        logger=Quiet()
        opts={'outtmpl':str(O/'%(id)s.%(ext)s'),'format':'bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080][ext=mp4]/b[height<=1080]',
          'merge_output_format':'mp4','ffmpeg_location':imageio_ffmpeg.get_ffmpeg_exe(),'quiet':True,'no_warnings':True,'noplaylist':True,'logger':logger,
          'retries':2,'fragment_retries':2,'socket_timeout':30,'concurrent_fragment_downloads':2,'writeinfojson':False,
          'writesubtitles':False,'writeautomaticsub':False,'ignoreerrors':False}
        # Subtitle failures must not discard an otherwise useful video.
        opts['ignoreerrors']='only_download'
        with yt_dlp.YoutubeDL(opts) as y:info=y.extract_info(url,download=True)
        assert info,'No video info returned'
        ident=info['id'];p=O/(ident+'.mp4');assert p.exists(),'Merged file missing'
        rec.update({k:info.get(k) for k in ['title','uploader','channel_url','duration','upload_date','chapters','license','width','height']})
        rec.update(status='complete',id=ident,path=str(p.relative_to(A)).replace('\\','/'),bytes=p.stat().st_size,sha256=sha(p),review_scope='Downloaded and hashed; visual or transcript review is recorded separately, not implied by download.')
    except Exception as e:rec.update(status='failed',error=str(e)[:500],download_messages=getattr(locals().get('logger'),'messages',[]) [-8:])
    if ident:(O/(ident+'.source.json')).write_text(json.dumps(rec,ensure_ascii=False,indent=2),encoding='utf-8')
    with lock:
        with (R/'video_downloads.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(rec,ensure_ascii=False)+'\n')
        print(json.dumps({k:rec.get(k) for k in ['id','title','status','bytes','duration','error']},ensure_ascii=False),flush=True)
    return rec
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(get,items))
target=R/(source.stem+'_downloads.json');target.write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print('BATCH COMPLETE',sum(x.get('status')=='complete' for x in results),'/',len(results),flush=True)
