"""One polite request at a time to Wikimedia Commons; waits as long as the server asks."""
import json,urllib.request,urllib.error,urllib.parse,time
def get(u):
    for i in range(12):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'video-research/1.0'}),timeout=60).read()
        except urllib.error.HTTPError as e:
            w=int(e.headers.get('retry-after') or 60)+5;print(e.code,'waiting',w,flush=True);time.sleep(w)
seen={}
for q in ['intitle:"Icon of the Seas"','"Icon of the Seas" ship']:
    b=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(format='json',action='query',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=50,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=500)))
    for p in json.loads(b or '{}').get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i['extmetadata'];g=lambda k:m.get(k,{}).get('value','')
        if i['width']>=1600:seen[p['title']]=dict(t=p['title'],w=i['width'],h=i['height'],lic=g('LicenseShortName'),by=g('Artist'),url=i['url'],th=i['thumburl'],page=i['descriptionurl'],d=g('ImageDescription')[:160])
    json.dump(list(seen.values()),open('photos/found.json','w'),indent=1,ensure_ascii=False);time.sleep(20)
for n,v in enumerate(seen.values()):print(n,v['t'][5:90],v['w'],v['h'],v['lic'])
