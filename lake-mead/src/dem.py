# mosaic of real elevation for a UTM box -> 16bit png
import sys,math,io,numpy as np,urllib.request as u,rasterio
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_bounds
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
def dem(x0,y0,x1,y1,px,z,out):
    from rasterio.warp import transform_bounds
    a,b,c,d=transform_bounds('EPSG:32611','EPSG:4326',x0,y0,x1,y1);n=2**z;X=lambda l:(l+180)/360*n;Y=lambda l:(1-math.asinh(math.tan(math.radians(l)))/math.pi)/2*n
    I0,I1,J0,J1=int(X(a)),int(X(c)),int(Y(d)),int(Y(b));H=np.zeros(((J1-J0+1)*256,(I1-I0+1)*256),np.float32)
    def t(q):i,j=q;p=np.asarray(Image.open(io.BytesIO(u.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{i}/{j}.png',timeout=20).read())).convert('RGB')).astype(np.float32);H[(j-J0)*256:(j-J0+1)*256,(i-I0)*256:(i-I0+1)*256]=p[...,0]*256+p[...,1]+p[...,2]/256-32768
    list(T(16).map(t,[(i,j) for i in range(I0,I1+1) for j in range(J0,J1+1)]));R=20037508.342789244;s=2*R/n
    D=np.zeros((px,px),np.float32);reproject(H,D,src_transform=from_bounds(-R+I0*s,R-(J1+1)*s,-R+(I1+1)*s,R-J0*s,H.shape[1],H.shape[0]),src_crs='EPSG:3857',dst_transform=from_bounds(x0,y0,x1,y1,px,px),dst_crs='EPSG:32611',resampling=Resampling.bilinear);D.astype('<f4').tofile(out);print(out,D.min(),D.max(),np.percentile(D,5))
dem(692000,3985000,762000,4055000,700,11,'big.f32');dem(702600,3987600,704600,3989600,500,15,'dam.f32')
