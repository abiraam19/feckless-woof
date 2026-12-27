import os,sys,re,urllib.request as u,numpy as np,rasterio
from rasterio.warp import reproject,Resampling,transform_bounds
from rasterio.transform import from_bounds
from concurrent.futures import ThreadPoolExecutor as T
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MULTIRANGE='YES',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif,.TIF')
from PIL import Image
# lon/lat box around Lake Mead, UTM 11N
X0,Y0,X1,Y1=692000,3985000,762000,4055000
def grab(urls,out,px,lo,hi,g=.62):
    A=np.zeros((3,px,px),np.float32)
    def one(b,url):
        with rasterio.open('/vsicurl/'+url) as s:
            d=np.zeros((px,px),np.float32);reproject(rasterio.band(s,1),d,dst_transform=from_bounds(X0,Y0,X1,Y1,px,px),dst_crs='EPSG:32611',resampling=Resampling.average,src_nodata=0);return b,d
    with T(6) as ex:
        for b,d in ex.map(lambda q:one(*q),urls):A[b]=np.where(A[b]>0,A[b],d)
    np.save(out+'.npy',A);v=np.clip((A-np.array(lo)[:,None,None])/(np.array(hi)-np.array(lo))[:,None,None],0,1)**g;Image.fromarray((v.transpose(1,2,0)*255).astype(np.uint8)).save(out+'.jpg',quality=90)
S='https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/11/S/';G='https://storage.googleapis.com/gcp-public-data-landsat/LE07/01/039/035/'
def cloud(t,m,d):
    try:
        import json;j=json.load(u.urlopen(f'{S}{t}/{m}/S2{d}/S2{d}.json',timeout=15));return j['properties'].get('eo:cloud_cover')
    except Exception as e:return None
if __name__=='__main__':
    if sys.argv[1]=='list':
        for t in('QA','QV'):
            for y,m in((2026,10),(2026,11)):
                x=u.urlopen(f'https://sentinel-cogs.s3.us-west-2.amazonaws.com/?list-type=2&delimiter=/&prefix=sentinel-s2-l2a-cogs/11/S/{t}/{y}/{m}/',timeout=15).read().decode()
                for i in re.findall(r'<Prefix>[^<]*/(S2[^/<]*)/</Prefix>',x):print(i,cloud(t,f'{y}/{m}',i[2:]))
