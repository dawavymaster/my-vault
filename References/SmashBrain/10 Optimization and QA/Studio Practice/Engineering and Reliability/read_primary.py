import urllib.request,re,html,sys
u=sys.argv[1]
s=urllib.request.urlopen(u,timeout=25).read().decode('utf-8')
a=s.find('<main'); b=s.find('</header>',a)
if a>=0 and b>=0:
 h=re.sub('<[^>]+>',' ',s[a:b]); print(html.unescape(h)[:350])
 s=s[b:]; s=s[:s.find('Latest  News')] if 'Latest  News' in s else s
s=re.sub('<script.*?</script>','',s,flags=re.S)
s=re.sub('<style.*?</style>','',s,flags=re.S)
s=re.sub('<[^>]+>',' ',s)
s=html.unescape(s)
s=s.split('Latest  News')[0]
s=re.sub(r'\s+',' ',s)
start=int(sys.argv[2]) if len(sys.argv)>2 else 0
print(s[start:start+30000])
