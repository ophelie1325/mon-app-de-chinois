# Fonds et tracés du module des Ming : « ocean » (de l’Afrique à la Chine) et « argent » (le Pacifique, des Andes à la Chine),
# Grand Canal et Grande Muraille (tracés SCHÉMATIQUES, de place en place), lieux sur les fonds « plaine » et « ports ».
# À lancer dans un dossier qui contient ne_50m_land, ne_50m_rivers_lake_centerlines (Natural Earth) et bd/u/ (paquet basemap-data).
# Pas de frontières : Cliopatria n’était pas accessible le 27 décembre 2026.
# Produit ming.json, zheng-he.webp et route-argent.webp.
import json,numpy as np,cv2,warnings; warnings.filterwarnings('ignore')
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from shapely.geometry import shape,box,Polygon,LineString
from shapely.ops import unary_union
from pyproj import Transformer
R=np.asarray(Image.open('bd/u/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB')); h,w=R.shape[:2]
G=[shape(z['geometry']).buffer(0) for z in json.load(open('ne_50m_land.geojson'))['features']]
RV=json.load(open('ne_50m_rivers_lake_centerlines.geojson'))['features']
W=358
def polys(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
def fond(lon0,lon1,lat0,lat1,out,riv,s=3,tol=.45,mi=2):
    """Projection équirectangulaire simple. Une longitude > 180 traverse le Pacifique."""
    k=W/(lon1-lon0); H=round((lat1-lat0)*k); f=lambda L:[((x-lon0)*k,(lat1-y)*k) for x,y in (q[:2] for q in L)]
    vue=box(-6,-6,W+6,H+6); dec=(0,360) if lon1>180 else (0,)
    P=[Polygon([(x+d,y) for x,y in p.exterior.coords]) for g in G for p in polys(g) for d in dec]
    P=[p for p in P if p.intersects(box(lon0-3,lat0-3,lon1+3,lat1+3))]
    T=[]
    for p in P:
        for q in polys(Polygon(f(p.exterior.coords)).buffer(0).intersection(vue).simplify(tol)):
            if q.area>=mi: T.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(q.exterior.coords)[:-1])+'Z')
    E=[]
    for z in RV:
        if z['geometry'] and str(z['properties'].get('name_en') or z['properties'].get('name')) in riv:
            g=shape(z['geometry'])
            for l in getattr(g,'geoms',[g]):
                q=LineString(f(l.coords)).intersection(vue).simplify(.4)
                for m in getattr(q,'geoms',[q]):
                    if m.geom_type=='LineString' and m.length>2: E.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in m.coords))
    X,Y=np.meshgrid(np.arange(W*s)+.5,np.arange(H*s)+.5); lon=((lon0+X/s/k+180)%360); lat=lat1-Y/s/k
    im=cv2.remap(R[:, :w//2],(lon/360*w-.5).astype(np.float32),((90-lat)/180*h-.5).astype(np.float32),cv2.INTER_CUBIC)
    im2=cv2.remap(R[:, w//2:],((lon-180)/360*w-.5).astype(np.float32),((90-lat)/180*h-.5).astype(np.float32),cv2.INTER_CUBIC)
    im=np.where((lon<180)[...,None],im,im2)
    m=np.zeros((H*s,W*s),np.uint8)
    for p in P: cv2.fillPoly(m,[(np.array(f(p.exterior.coords))*s).astype(np.int32)],255)
    m=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.
    a=im.astype(np.float32); g=a.mean(2,keepdims=True); a=np.clip(((g+(a-g)*.62)-128)*1.18+140,0,255)*np.array([1.,.985,.93])
    Image.fromarray(np.clip(a*m+np.array([214,229,238.])*(1-m),0,255).astype(np.uint8)).save(out,quality=80)
    print(out,W,H); return dict(vb=f'0 0 {W} {H}',land=''.join(T),riv=''.join(E)),f
D=lambda f,*L:''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in f(l)) for l in L)
pt=lambda f,o:{k:[round(c,1) for c in f([v])[0]] for k,v in o.items()}
J={}
J['ocean'],f=fond(33,127,-13,42,'zheng-he.webp',{'Yangtze','Yellow','Huang','Huang He','Tongtian'})
sud=[(121.9,31.4),(122.6,29),(120,25.2),(114.5,20.5),(110.6,13.5),(107.3,6.5),(104.9,2)]
J['ocean']['route']=D(f,[(118.8,32.05)]+sud+[(103.9,1.1),(102.0,2.1),(98.6,5.2),(94.6,6.4),(86,5.4),(80.2,5.8),(76.6,7.8),(75.4,11.2)],
  [(104.9,2),(106.4,-3),(108.6,-6.2),(110.4,-6.8)],[(75.4,11.2),(66,18.5),(59.8,24.6),(56.6,26.7)],[(75.4,11.2),(62,13.5),(51.5,13.2),(45,12.5)],[(75.4,11.2),(62,6),(47,1.2),(40.4,-3.1)])
J['ocean']['pts']=pt(f,dict(nankin=(118.8,32.05),srilanka=(80.2,6.05),malacca=(102.25,2.2),java=(110.4,-6.95),inde=(78,18.5),arabie=(49,20),afrique=(39.5,3)))
J['argent'],g=fond(95,303,-38,52,'route-argent.webp',{'Yangtze','Yellow','Huang','Huang He','Tongtian'})
J['argent']['route']=D(g,[(289.5,-18.3),(281.5,-11),(278,-2),(270,8),(260.2,16.6),(245,13.5),(200,12.5),(145,13.2),(126.5,12.6),(121,14.4)],[(120.6,14.7),(118.6,19.5),(118.3,24.3)],[(131.6,34.6),(127,31.5),(122.2,30.8)])
J['argent']['pts']=pt(g,dict(andes=(294.25,-19.6),acapulco=(260.1,16.85),manille=(121,14.6),japon=(132.4,35.1),fujian=(118.1,24.6),chine=(107,33),pacifique=(200,20)))
def proj(p,b):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
PL=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=34 +lon_0=111',(-1250000,-1200000,1250000,1050000))
PO=proj('+proj=aea +lat_1=5 +lat_2=35 +lat_0=22 +lon_0=104',(-2000000,-2350000,2450000,2150000))
J['canal']=D(PL,[(116.4,39.9),(116.66,39.9),(117.2,39.13),(116.85,38.3),(116.3,37.45),(115.7,36.85),(116.35,35.6),(116.58,35.4),(117.2,34.27),(118.3,33.95),(119.0,33.55),(119.43,32.39),(119.45,32.2),(120.3,31.55),(120.6,31.3),(120.16,30.27)])
J['muraille']=D(PL,[(98.22,39.8),(100.4,39.1),(102.6,38.2),(104.1,37.3),(105.2,37.55),(105.9,38.5),(106.7,38.3),(107.4,37.8),(109.75,38.35),(111.3,39.45),(113.3,40.35),(114.9,40.85),(116.0,40.4),(117.15,40.68),(118.3,40.4),(119.75,40.0)])
J['pP']=pt(PL,dict(jiayuguan=(98.22,39.8),tumu=(115.6,40.38),shanhaiguan=(119.75,40.0),nanwang=(116.35,35.6),suzhou=(120.6,31.3),songjiang=(121.23,31.03)))
J['pB']=pt(PO,dict(macao=(113.55,22.2),yuegang=(117.8,24.45),zhejiang=(120,29),fujian=(117.9,26.2),ningbo=(121.55,29.87)))
json.dump(J,open('ming.json','w'),ensure_ascii=False); print({k:len(str(v)) for k,v in J.items()}); print({k:J[k] for k in('pP','pB')},J['ocean']['pts'],J['argent']['pts'])
