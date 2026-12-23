# Source des tracés : télécharger cliopatria.geojson et les couches Natural Earth 1:50m dans x/ et ., puis lancer.
import json,numpy as np,cv2
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from pyproj import Transformer
from shapely.geometry import shape,box
from shapely.ops import unary_union
R=np.asarray(Image.open('bd/u/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB'))
H,W=R.shape[:2]
land=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('ne_50m_land.geojson'))['features']]).intersection(box(50,-15,165,75))
def mk(proj,b,w,vb,out,scale):
    # b: bornes projetées pour 358 unités ; vb: fenêtre en unités
    k=(b[2]-b[0])/358; x0,y0,vw,vh=vb; ow,oh=int(vw*scale),int(vh*scale)
    X,Y=np.meshgrid(np.arange(ow)+.5,np.arange(oh)+.5)
    px=b[0]+(x0+X/scale)*k; py=b[3]-(y0+Y/scale)*k
    lon,lat=Transformer.from_crs(proj,4326,always_xy=True).transform(px,py)
    mx=((lon+180)/360*W-.5).astype(np.float32); my=((90-lat)/180*H-.5).astype(np.float32)
    im=cv2.remap(R[:, :8*W//8],mx,my,cv2.INTER_CUBIC) if W<32767 else None
    m=np.zeros((oh,ow),np.uint8); T=Transformer.from_crs(4326,proj,always_xy=True)
    P=[]
    for p in land.geoms:
        x,y=T.transform(*np.array(p.exterior.coords).T[:2]); P.append(np.stack([((np.array(x)-b[0])/k-x0)*scale,((b[3]-np.array(y))/k-y0)*scale],1).astype(np.int32))
    cv2.fillPoly(m,P,255); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.
    a=im.astype(np.float32); sat=.62; g=a.mean(2,keepdims=True); a=g+(a-g)*sat
    a=np.clip((a-128)*1.18+140,0,255); a=a*np.array([1.,.985,.93]); 
    sea=np.full_like(a,0)+np.array([214,229,238],np.float32)
    o=np.clip(a*m+sea*(1-m),0,255).astype(np.uint8); Image.fromarray(o).save(out,quality=80); print(out,o.shape)
A=("+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105",(-2900000,-2150000,2900000,2550000))
B=("+proj=aea +lat_1=5 +lat_2=35 +lat_0=22 +lon_0=104",(-2000000,-2350000,2450000,2150000))
mk(*A,0,(0,0,358,290),'relA.webp',3)
mk(*B,0,(0,60,358,302),'relB.webp',2.6)
mk(*B,0,(178,56,164,132),'relC.webp',6)
