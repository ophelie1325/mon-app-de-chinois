# Fond « plaine » : la Chine du Nord et du Yangtze, pour les périodes anciennes.
# À lancer dans un dossier qui contient les couches Natural Earth
# (ne_50m_land, ne_10m_rivers_lake_centerlines) et bd/u/ (paquet basemap-data).
# AUCUNE FRONTIÈRE ICI : contrôle du 26 décembre 2026, Cliopatria place mal les États d’avant 221 av. J.-C.
# (Zhao et Wei inversés, Qin et Zhou hors de la vallée de la Wei). On pose des lieux, pas des contours.
# Produit plaine.json (côtes, fleuves, lieux) et plaine.webp (relief).
import json,sys,warnings; warnings.filterwarnings('ignore')
from shapely.geometry import shape,box,Polygon,LineString
from shapely.ops import unary_union
from pyproj import Transformer
PROJ='+proj=aea +lat_1=25 +lat_2=47 +lat_0=34 +lon_0=111'; B=(-1250000,-1200000,1250000,1050000); W=358; H=322
T=Transformer.from_crs(4326,PROJ,always_xy=True); k=W/(B[2]-B[0])
f=lambda c:[((x-B[0])*k,(B[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
vue=box(-6,-6,W+6,H+6)
def polys(g):
    g=g if g.geom_type!='GeometryCollection' else unary_union([x for x in g.geoms if x.area>0])
    return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
def P(g,tol=.5,mi=2.5):
    o=[]
    for p in polys(g):
        for q in polys(Polygon(f(p.exterior.coords)).buffer(0).intersection(vue).simplify(tol)):
            if q.area>=mi: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(q.exterior.coords)[:-1])+'Z')
    return ''.join(o)
def L(g,tol=.4):
    o=[]
    for l in getattr(g,'geoms',[g]):
        q=LineString(f(l.coords)).intersection(vue).simplify(tol)
        for m in getattr(q,'geoms',[q]):
            if m.geom_type=='LineString' and m.length>2: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in m.coords))
    return ''.join(o)
land=unary_union([shape(z['geometry']).buffer(0) for z in json.load(open('ne_50m_land.geojson'))['features']]).intersection(box(80,10,145,60))
riv=json.load(open('ne_10m_rivers_lake_centerlines.geojson'))['features']
NOMS={'Yangtze','Chang Jiang','Yellow','Huang','Huang He','Tongtian','Jinsha','Huai','Wei','Han','Min'}
zone=box(97,20,126,46); choix=[(str(z['properties'].get('name_en') or z['properties'].get('name')),shape(z['geometry'])) for z in riv if z['geometry'] and shape(z['geometry']).intersects(zone)]
if '-v' in sys.argv: print(sorted({n for n,_ in choix}))
riviere=unary_union([g for n,g in choix if n in NOMS or n.replace(' River','') in NOMS])
J=dict(vb=f'0 0 {W} {H}',land=P(land),riv=L(riviere))
V=dict(banpo=(109.05,34.27),hemudu=(121.35,29.96),yangshao=(111.78,34.81),hongshan=(118.97,42.28),liangzhu=(119.99,30.40),majiayao=(103.85,35.35),shimao=(110.32,38.57),baodun=(103.75,30.45),
 erlitou=(112.69,34.69),anyang=(114.31,36.12),sanxingdui=(104.20,31.0),lu=(116.99,35.60),jin=(111.55,35.73),luoyang=(112.45,34.67),hao=(108.73,34.23),linzi=(118.30,36.85),changping=(112.92,35.80),dujiangyan=(103.61,31.0),xian=(108.94,34.34), ningbo=(121.55,29.87), hangzhou=(120.16,30.27), chengdu=(104.07,30.66),
 # capitales vers 600 puis vers 300 av. J.-C.
 yong=(107.40,34.50), ying=(112.18,30.42), xintian=(111.37,35.62), ji=(116.35,39.88), xinzheng=(113.73,34.40), handan=(114.45,36.57), daliang=(114.32,34.79), xianyang=(108.75,34.38), ba=(106.55,29.57),
 yz=(114.8,30.1),jaune=(110.6,38.2),jauneE=(116.3,36.6),huai=(116.6,32.65),wei=(107.2,34.35))
J['pts']={n:[round(v,1) for v in f([p])[0]] for n,p in V.items()}
# La ligne Qinling-Huai, tracé schématique : crête des Qinling, puis rivière Huai.
J['ligne']='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in f([(104.6,33.9),(106.6,33.9),(108.5,33.85),(110.3,34.05),(111.8,33.5),(113.3,32.45),(115.4,32.4),(117.2,32.95),(118.6,33.2),(120.3,34.1)]))
json.dump(J,open('plaine.json','w'),ensure_ascii=False)
print(J['pts'],len(J['land']),len(J['riv']))
import numpy as np,cv2
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
R=np.asarray(Image.open('bd/u/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB')); h,w=R.shape[:2]; s=3
X,Y=np.meshgrid(np.arange(W*s)+.5,np.arange(H*s)+.5)
lon,lat=Transformer.from_crs(PROJ,4326,always_xy=True).transform(B[0]+X/s/k,B[3]-Y/s/k)
im=cv2.remap(R[:h//2,w//2:],((lon)/360*w-.5).astype(np.float32),((90-lat)/180*h-.5).astype(np.float32),cv2.INTER_CUBIC)
m=np.zeros((H*s,W*s),np.uint8)
cv2.fillPoly(m,[(np.array(f(p.exterior.coords))*s).astype(np.int32) for p in polys(land)],255); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.
a=im.astype(np.float32); g=a.mean(2,keepdims=True); a=np.clip(((g+(a-g)*.62)-128)*1.18+140,0,255)*np.array([1.,.985,.93])
Image.fromarray(np.clip(a*m+np.array([214,229,238.])*(1-m),0,255).astype(np.uint8)).save('plaine.webp',quality=80)
