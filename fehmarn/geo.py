"""Real satellite crop + true positions. 1 image px = 10 m (Sentinel-2, 27 Sep 2026 and 26 Jul 2019)."""
import rasterio,json,math
from rasterio.windows import Window
from PIL import Image,ImageEnhance
import concurrent.futures as cf
B="https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/32/U/PF/"
J={'space2026':B+'2026/9/S2C_32UPF_20260927_0_L2A/TCI.tif','space2019':B+'2019/7/S2A_32UPF_20190726_1_L2A/TCI.tif'}
R0,C0=3475,3792
def go(k):
    with rasterio.open(J[k]) as d: a=d.read([1,2,3],window=Window(C0,R0,2160,3840))
    Image.fromarray(a.transpose(1,2,0)).save(f'photos/{k}.jpg',quality=94)
with cf.ThreadPoolExecutor(2) as e: list(e.map(go,J))
# measured in the photo (crop px): the coast where the road meets the sea, the German end, the two ships
ox,oy=226,-33; dk=(1676.6-ox,727-oy); de=(918-ox,2312-oy); s1=(1644.5-ox,794.5-oy); s2=(1638.5-ox,807.5-oy)
dist=lambda a,b:math.hypot(a[0]-b[0],a[1]-b[1])*10
print('coast to coast',round(dist(dk,de)),'m | ships apart',round(dist(s1,s2)),'m | ship pair from Danish coast',round((dist(dk,s1)+dist(dk,s2))/2),'m')
json.dump(dict(dk=dk,de=de,s1=s1,s2=s2),open('photos/geo.json','w'))
