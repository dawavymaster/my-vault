from pathlib import Path
import re,json,yt_dlp
import html
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
h=(R/'session007-line-work-page.html').read_text(encoding='utf-8');text=html.unescape(re.sub('<[^>]+>', ' ', re.sub('<script.*?</script>', '', h, flags=re.S)));(R/'session007-line-work-page.txt').write_text(text,encoding='utf-8');print(text[:9000])
with yt_dlp.YoutubeDL(dict(quiet=True,no_warnings=True,skip_download=True,extract_flat=True)) as y: d=y.extract_info('ytsearch5:Warframe 1999 animated prologue THE LINE',download=False)
print(json.dumps([{k:e.get(k) for k in ['id','title','channel','url']} for e in d.get('entries',[])],indent=2))

