from pathlib import Path
import urllib.request,json,concurrent.futures,re,html
R=Path(__file__).parent
sources=[('koda','https://devforum.roblox.com/t/koda-general-portfolio-ui-programming/3087395'),('candy','https://devforum.roblox.com/t/ui-portfolio-mrcandydevs-ui-design-portfolio-updated-2026/3435967'),('chenami','https://devforum.roblox.com/t/chenami-user-interface-portfolio-uiux/455344'),('snow','https://devforum.roblox.com/t/open-metatablesnow-uiux-design-portfolio-2-years-of-experience/3656083'),('techno','https://devforum.roblox.com/t/ui-portfolio-technozentuz/1222427')]
def get(s):
 name,url=s
 req=urllib.request.Request(url+'.json',headers={'User-Agent':'Mozilla/5.0'})
 d=json.load(urllib.request.urlopen(req,timeout=35))
 (R/(name+'_source.json')).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
 post=d['post_stream']['posts'][0]
 imgs=[]
 for attrs,inner in re.findall(r'<a\b([^>]*class="lightbox"[^>]*)>(.*?)</a>',post['cooked'],re.S):
  href=re.search(r'href="([^"]+)"',attrs);alt=re.search(r'alt="([^"]*)"',inner)
  if href: imgs.append({'url':html.unescape(href.group(1)),'alt':html.unescape(alt.group(1)) if alt else ''})
 return {'creator':name,'source':url,'created':post['created_at'],'updated':post['updated_at'],'images':imgs}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 out=[]
 for result in ex.map(get,sources):out.append(result)
(R/'ui_source_inventory.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=True))
