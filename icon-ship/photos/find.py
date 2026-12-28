import json,urllib.request,urllib.parse,time,sys
def api(**p):
    p.update(format='json',action='query')
    r=urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p),headers={'User-Agent':'video-research/1.0'})
    for i in range(6):
        try:return json.load(urllib.request.urlopen(r,timeout=30))
        except Exception as e:print('retry',e,file=sys.stderr);time.sleep(6*(i+1))
seen={}
for q in ['"Icon of the Seas"','"Star of the Seas" cruise 2025','Icon of the Seas Turku shipyard','Azipod','Wärtsilä 46 engine ship','ship engine control room cruise','cruise ship laundry crew','reverse osmosis desalination seawater membranes ship']:
    d=api(generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=40,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=500)
    for p in (d or {}).get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i['extmetadata'];g=lambda k:m.get(k,{}).get('value','')
        if i['width']<1600 or p['title'] in seen:continue
        seen[p['title']]=dict(t=p['title'],w=i['width'],h=i['height'],lic=g('LicenseShortName'),by=g('Artist'),url=i['url'],th=i['thumburl'],page=i['descriptionurl'],d=g('ImageDescription')[:160],q=q)
    time.sleep(3)
json.dump(list(seen.values()),open('photos/found.json','w'),indent=1,ensure_ascii=False)
for n,v in enumerate(seen.values()):print(n,v['q'][:18],'|',v['t'][5:85],v['w'],v['h'],v['lic'])
