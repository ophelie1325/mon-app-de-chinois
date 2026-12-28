# La Chine d’aujourd’hui (depuis 1978) : trois fonds et des lieux.
# « delta » : la côte du Guangdong et du Fujian (zones économiques spéciales, Hong Kong, Macao).
# « nordest » : la première région industrielle (Shenyang, Liaoyang, Daqing).
# « mer » : la mer de Chine méridionale. AUCUNE LIMITE EN MER : la zone est disputée, on pose des lieux, pas des tracés.
# À lancer dans un dossier qui contient land_10m.geojson et land_50m.geojson (Natural Earth, paquet npm « world-atlas », converti
# par « topojson-client »), et bd/u/ (paquet pip « basemap-data »). Produit aujourdhui.json, delta.webp, nord-est.webp et mer-du-sud.webp.
import json,numpy as np,cv2,warnings; warnings.filterwarnings('ignore')
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from shapely.geometry import shape,box,Polygon
from pyproj import Transformer
R=np.asarray(Image.open('bd/u/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB')); h,w=R.shape[:2]
W=358; s=3
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
def fond(terre,lon0,lon1,lat0,lat1,out,tol,mi):
    k=W/(lon1-lon0); ky=k/np.cos(np.radians((lat0+lat1)/2)); H=round((lat1-lat0)*ky)
    f=lambda L:[((x-lon0)*k,(lat1-y)*ky) for x,y in (q[:2] for q in L)]
    vue=box(-6,-6,W+6,H+6); zone=box(lon0-1,lat0-1,lon1+1,lat1+1); T=[]
    for z in json.load(open(terre))['features']:
        for p in polys(shape(z['geometry']).buffer(0).intersection(zone)):
            for q in polys(Polygon(f(p.exterior.coords)).buffer(0).intersection(vue).simplify(tol)):
                if q.area>=mi: T.append(q)
    X,Y=np.meshgrid(np.arange(W*s)+.5,np.arange(H*s)+.5); lon=lon0+X/s/k; lat=lat1-Y/s/ky
    im=cv2.remap(R[:,w//2:],(lon/360*w-.5).astype(np.float32),((90-lat)/180*h-.5).astype(np.float32),cv2.INTER_CUBIC)
    m=np.zeros((H*s,W*s),np.uint8)
    for q in T: cv2.fillPoly(m,[(np.array(q.exterior.coords)*s).astype(np.int32)],255)
    m=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.
    a=im.astype(np.float32); g=a.mean(2,keepdims=True); a=np.clip(((g+(a-g)*.62)-128)*1.18+140,0,255)*np.array([1.,.985,.93])
    Image.fromarray(np.clip(a*m+np.array([214,229,238.])*(1-m),0,255).astype(np.uint8)).save(out,quality=80); print(out,W,H,len(T))
    return dict(vb=f'0 0 {W} {H}',land=''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(q.exterior.coords)[:-1])+'Z' for q in T)),f
pt=lambda f,o:{k:[round(float(c),1) for c in f([v])[0]] for k,v in o.items()}
J={}
J['delta'],f=fond('land_10m.geojson',111.0,119.4,20.9,25.4,'delta.webp',.35,.6)
J['delta']['pts']=pt(f,dict(canton=(113.26,23.13),shenzhen=(114.06,22.56),zhuhai=(113.55,22.29),shantou=(116.69,23.37),xiamen=(118.09,24.48),hongkong=(114.17,22.29),macao=(113.55,22.18)))
J['mer'],g=fond('land_50m.geojson',99.5,122.5,0.5,24.5,'mer-du-sud.webp',.4,1.5)
J['mer']['pts']=pt(g,dict(hainan=(109.7,19.2),paracels=(112.0,16.5),spratleys=(114.3,9.9),scarborough=(117.76,15.15)))
J['nordest'],e=fond('land_50m.geojson',114.0,134.0,38.4,48.6,'nord-est.webp',.35,1)
J['nordest']['pts']=pt(e,dict(shenyang=(123.43,41.8),liaoyang=(123.18,41.27),daqing=(125.1,46.6),harbin=(126.63,45.75),pekin=(116.4,39.9)))
def proj(p,b):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
AS=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',(-2900000,-2150000,2900000,2550000))   # fond « asie »
OC=lambda c:[((x-33)*358/94,(42-y)*358/94) for x,y in c]                                           # fond « ocean »
J['pA']=pt(AS,dict(pekin=(116.4,39.9),wuhan=(114.29,30.58),shenzhen=(114.06,22.56),zhuhai=(113.55,22.29),shanghai=(121.47,31.23),shenyang=(123.43,41.8),liaoyang=(123.18,41.27),daqing=(125.1,46.6),harbin=(126.63,45.75),sichuan=(103.5,31.0),lhassa=(91.13,29.65),shibadong=(109.47,28.4),liangjiahe=(110.0,36.88),canton=(113.26,23.13),urumqi=(87.62,43.82),kunming=(102.83,24.88),hangzhou=(120.15,30.27),taipei=(121.56,25.04),guazhou=(95.8,40.5),tengger=(105.0,37.55)))
PLA=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=34 +lon_0=111',(-1250000,-1200000,1250000,1050000))  # fond « plaine »
J['pP']=pt(PLA,dict(xiaogang=(117.77,32.83)))
J['pO']=pt(OC,dict(pekin=(116.4,39.9),hambantota=(81.1,6.12),gwadar=(62.33,25.12),malaisie=(102.0,4.0),venise=(12.3,45.4)))
json.dump(J,open('aujourdhui.json','w'),ensure_ascii=False)
for k in J: print(k,J[k].get('pts',J[k]),len(J[k].get('land','')))
