# Tracés des premiers empires : Qin et Han (fond « asie » des Qing), Nord et Sud (fond « plaine »), et fond « ouest ».
# À lancer dans un dossier qui contient x/cliopatria.geojson, les couches Natural Earth
# (ne_50m_land, ne_50m_rivers_lake_centerlines, ne_10m_rivers_lake_centerlines) et bd/u/ (paquet basemap-data).
# Contours comparés au texte et aux capitales le 26 décembre 2026. Écartés : le Nord de 316 à 370 et de 420 à 450
# (Cliopatria y laisse aux Jin puis aux Song des terres que le texte dit perdues), et les oasis de l’Ouest (dates décalées).
# Produit empires.json et ouest.webp.
import json,warnings; warnings.filterwarnings('ignore')
from shapely.geometry import shape,box,Polygon,LineString
from shapely.ops import unary_union
from pyproj import Transformer
def proj(p,b,W):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
ASIE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',(-2900000,-2150000,2900000,2550000),358)
PLAINE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=34 +lon_0=111',(-1250000,-1200000,1250000,1050000),358)
OP,OB='+proj=aea +lat_1=30 +lat_2=43 +lat_0=37 +lon_0=90',(-2250000,-900000,2150000,1100000); OW,OH=358,round(358*(OB[3]-OB[1])/(OB[2]-OB[0]))
OUEST=proj(OP,OB,OW)
def polys(g):
    return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon'] if g.geom_type!='GeometryCollection' else [q for x in g.geoms for q in polys(x)]
def P(g,f,H,tol=.5,mi=2.5):
    o=[]
    for p in polys(g):
        for q in polys(Polygon(f(p.exterior.coords)).buffer(0).intersection(box(-6,-6,364,H+6)).simplify(tol)):
            if q.area>=mi: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(q.exterior.coords)[:-1])+'Z')
    return ''.join(o)
def L(g,f,H,tol=.4):
    o=[]
    for l in getattr(g,'geoms',[g]):
        q=LineString(f(l.coords)).intersection(box(-6,-6,364,H+6)).simplify(tol)
        for m in getattr(q,'geoms',[q]):
            if m.geom_type=='LineString' and m.length>2: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in m.coords))
    return ''.join(o)
D=json.load(open('x/cliopatria.geojson'))['features']
def at(n,y):
    G=[shape(f['geometry']).buffer(0) for f in D if f['properties']['Name']==n and f['properties']['FromYear']<=y<=f['properties']['ToYear']]
    assert G,(n,y); return unary_union(G)
land=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('ne_50m_land.geojson'))['features']])
def riv(fic,ns,z): return unary_union([shape(f['geometry']) for f in json.load(open(fic))['features'] if f['geometry'] and str(f['properties'].get('name_en') or f['properties'].get('name')) in ns and shape(f['geometry']).intersects(z)])
J={}
J['han']={y:P(at('Qin Dynasty' if y<-206 else 'Han Dynasty',y).intersection(land),ASIE,290,.6) for y in (-218,-210,-200,-120,-100,-87)}
NS={210:['Han Dynasty','Eastern Wu'],250:['Cao Wei','Shu Han','Eastern Wu'],285:['Western Jin'],380:['Former Qin','Western Jin'],495:['Northern Wei','Southern Qi'],535:['Western Wei','Eastern Wei','Liang Dynasty']}
J['nordsud']={y:''.join(P(at(n,y).intersection(land),PLAINE,322,.6) for n in N) for y,N in NS.items()}
# Les deux rivières que le canal Lingqu relie : le Xiang, au nord, et la rivière des Perles, au sud.
J['sud']=L(riv('ne_10m_rivers_lake_centerlines.geojson',{'Xiang','Hongshui','Quan','Xun','Xi','Liu'},box(104,21,115,30)),PLAINE,322)
J['ouest']=dict(vb=f'0 0 {OW} {OH}',land=P(land.intersection(box(50,10,150,65)),OUEST,OH),riv=L(riv('ne_50m_rivers_lake_centerlines.geojson',{'Yangtze','Yellow','Huang','Tongtian','Tarim','Yarkand'},box(60,25,120,50)),OUEST,OH))
q=lambda F,o:{k:[round(c,1) for c in F([v])[0]] for k,v in o.items()}
J['pA']=q(ASIE,dict(xian=(108.94,34.34),luoyang=(112.45,34.67),canton=(113.26,23.13),qilian=(99.5,39.2),gobi=(105,43.5),steppe=(103,47.3)))
J['pP']=q(PLAINE,dict(lingqu=(110.67,25.6),liye=(109.45,28.77),shuihudi=(113.48,30.57),nankin=(118.78,32.05),falaises=(113.62,29.87),yungang=(113.13,40.11),longmen=(112.47,34.55),pingcheng=(113.3,40.08)))
J['pO']=q(OUEST,dict(xian=(108.94,34.34),loulan=(89.9,40.52),koutcha=(82.96,41.72),khotan=(79.93,37.11),ferghana=(71.8,40.4),bactres=(66.9,36.76),dunhuang=(94.66,40.14)))
json.dump(J,open('empires.json','w'),ensure_ascii=False)
print(J['pA'],J['pP'],J['pO'],OH,{k:len(str(v)) for k,v in J.items()})
import numpy as np,cv2
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
R=np.asarray(Image.open('bd/u/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB')); h,w=R.shape[:2]; s=3; k=OW/(OB[2]-OB[0])
X,Y=np.meshgrid(np.arange(OW*s)+.5,np.arange(OH*s)+.5)
lon,lat=Transformer.from_crs(OP,4326,always_xy=True).transform(OB[0]+X/s/k,OB[3]-Y/s/k)
im=cv2.remap(R[:h//2,w//2:],(lon/360*w-.5).astype(np.float32),((90-lat)/180*h-.5).astype(np.float32),cv2.INTER_CUBIC)
m=np.zeros((OH*s,OW*s),np.uint8)
cv2.fillPoly(m,[(np.array(OUEST(p.exterior.coords))*s).astype(np.int32) for p in polys(land.intersection(box(50,10,150,65)))],255); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.
a=im.astype(np.float32); g=a.mean(2,keepdims=True); a=np.clip(((g+(a-g)*.62)-128)*1.18+140,0,255)*np.array([1.,.985,.93])
Image.fromarray(np.clip(a*m+np.array([214,229,238.])*(1-m),0,255).astype(np.uint8)).save('ouest.webp',quality=80)
