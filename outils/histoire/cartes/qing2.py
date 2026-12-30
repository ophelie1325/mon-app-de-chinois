# Les Qing, cours réécrit (30 décembre 2026) : fonds « nord-est en grand », « mer Jaune », « golfe », « Hong Kong », « départs »,
# étapes de la conquête et terres cédées. À lancer dans un dossier qui contient x/cliopatria.geojson, les couches Natural Earth
# (ne_50m_land, ne_10m_land, ne_10m_rivers_lake_centerlines, ne_10m_admin_1_states_provinces, ne_10m_geography_regions_polys, en .geojson)
# et bd/ (paquet pip « basemap-data »). Produit qing2.json et les images qing-*.webp.
import json,numpy as np,cv2,warnings,math; warnings.filterwarnings('ignore')
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from shapely.geometry import shape,box,Polygon,LineString,Point
from shapely.ops import unary_union,transform
from shapely.affinity import translate
from pyproj import Transformer
R=np.asarray(Image.open('bd/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB')); h,w=R.shape[:2]
R=np.concatenate([R,R],1)          # deux tours, pour passer 180°
W=358; s=3
lis=lambda n:json.load(open(n+'.geojson'))['features']
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
lignes=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='LineString']
L50=unary_union([shape(f['geometry']).buffer(0) for f in lis('ne_50m_land')]); L10=unary_union([shape(f['geometry']).buffer(0) for f in lis('ne_10m_land')])
RIV=lis('ne_10m_rivers_lake_centerlines'); REG={f['properties'].get('NAME') or f['properties'].get('name'):shape(f['geometry']).buffer(0) for f in lis('ne_10m_geography_regions_polys')}
PRO={f['properties']['name']:shape(f['geometry']).buffer(0) for f in lis('ne_10m_admin_1_states_provinces') if f['properties']['admin']=='China'}
CL=json.load(open('x/cliopatria.geojson'))['features']
at=lambda n,y: unary_union([shape(f['geometry']).buffer(0) for f in CL if f['properties']['Name']==n and f['properties']['FromYear']<=y<=f['properties']['ToYear']])
def chem(g,tol,mi):
    o=[]
    for p in polys(g):
        for q in polys(p.simplify(tol)):
            if q.area>=mi: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(q.exterior.coords)[:-1])+'Z')
    return ''.join(o)
def trait(g,tol,mi=2):
    return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in l.simplify(tol).coords) for l in lignes(g) if l.length>mi)
def fond(terre,lon0,lon1,lat0,lat1,out,tol,mi,riv=(),plat=False):
    k=W/(lon1-lon0); ky=k/np.cos(np.radians((lat0+lat1)/2)); H=round((lat1-lat0)*ky)
    t=lambda x,y,z=None:((np.asarray(x)-lon0)*k,(lat1-np.asarray(y))*ky)
    vue=box(-6,-6,W+6,H+6); zone=box(lon0-1,lat0-1,min(180,lon1+1),lat1+1)
    g=terre.intersection(zone)
    if lon1>180: g=unary_union([g,translate(terre.intersection(box(-180,lat0-1,lon1-360+1,lat1+1)),360,0)])
    T=transform(t,g).intersection(vue)
    X,Y=np.meshgrid(np.arange(W*s)+.5,np.arange(H*s)+.5); lon=lon0+X/s/k; lat=lat1-Y/s/ky
    im=cv2.remap(R[:,w//2:w//2+min(32000,w)],(lon/360*w-.5).astype(np.float32),((90-lat)/180*h-.5).astype(np.float32),cv2.INTER_CUBIC)
    m=np.zeros((H*s,W*s),np.uint8)
    for q in polys(T): cv2.fillPoly(m,[(np.array(q.exterior.coords)*s).astype(np.int32)],255)
    m=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.
    a=im.astype(np.float32); gr=a.mean(2,keepdims=True); a=np.clip(((gr+(a-gr)*.62)-128)*1.18+140,0,255)*np.array([1.,.985,.93])
    if plat: a=np.full_like(a,0)+np.array([232,224,200.])
    Image.fromarray(np.clip(a*m+np.array([214,229,238.])*(1-m),0,255).astype(np.uint8)).save(out,quality=80)
    rv=unary_union([shape(f['geometry']) for f in RIV if f['geometry'] and str(f['properties'].get('name_en') or f['properties'].get('name')) in riv]) if riv else None
    d=dict(vb=f'0 0 {W} {H}',land=chem(T,tol,mi),riv=trait(transform(t,rv.intersection(zone)),.5) if riv else '')
    print(out,W,H,len(d['land']),len(d['riv'])); return d,t,vue
pt=lambda t,o:{k:[round(float(c),1) for c in t(*v)] for k,v in o.items()}
J={}
# 1.1 : le pays des Jurchens. Zones : régions physiques de Natural Earth.
d,t,v=fond(L50,113.5,136.5,36.5,54.2,'qing-nordest.webp',.4,1.5,('Amur','Heilongjiang','Songhua','Sungari','Nen','Liao','Ussuri','Yalu','Ergun','Argun','Xar Moron','Huang','Yellow','Tumen','Shilka'))
z=lambda *n:chem(transform(t,unary_union([REG[x] for x in n]).intersection(L50)).intersection(v),.8,6)
# Les monts Changbai ne sont pas dans Natural Earth : tracé schématique, le long de la frontière avec la Corée et au nord-est.
REG['Changbai']=Polygon([(123.9,40.5),(125.2,40.7),(126.8,41.5),(128.3,41.6),(129.6,42.4),(130.8,42.9),(131.2,44.2),(131.0,45.6),(129.8,46.0),(128.6,45.2),(127.6,44.2),(126.6,43.3),(125.4,42.4),(124.4,41.5)]).buffer(.25)
J['nordest']=dict(d,foret=z('GREATER KHINGAN RANGE','Lesser Khingan Range','Changbai'),plaine=z('MANCHURIAN PLAIN'),
  pts=pt(t,dict(khingan=(121.4,48.6),pkhingan=(128.6,48.6),changbai=(128.1,42.1),amour=(126.6,51.6),plaine=(124.4,45.0),pekin=(116.4,39.9),shanhai=(119.78,40.0),jurchens=(125.3,42.6),shenyang=(123.43,41.8),ming=(115.6,38.0),coree=(127.3,39.4),hetuala=(124.9,41.7))))
g=REG['Hamgyong Mts.'];print('hamgyong',g.bounds,'names riv',sorted({str(f['properties'].get('name_en') or f['properties'].get('name')) for f in RIV if f['geometry'] and shape(f['geometry']).intersects(box(117,40,136,53))}))
# 3.3 : la guerre contre le Japon
d,t,v=fond(L50,112.5,133.5,21.3,42.3,'qing-mer-jaune.webp',.4,1.5,('Yangtze','Chang Jiang','Huang','Yellow','Yalu','Liao'))
P=dict(seoul=(126.98,37.57),merjaune=(123.6,39.2),portarthur=(121.25,38.81),weihaiwei=(122.18,37.5),shimonoseki=(130.94,33.96),taiwan=(120.95,23.75),pekin=(116.4,39.9),shanghai=(121.47,31.23),penghu=(119.57,23.57),liaodong=(122.5,40.0),coree=(127.6,36.3),japon=(131.4,32.6),shandong=(118.2,36.3))
J['merjaune']=dict(d,pts=pt(t,P)); anneau=lambda c,r:chem(Point(*c).buffer(r,quad_segs=8),.01,1); J['merjaune']['tr']=[anneau(J['merjaune']['pts'][k],r) for k,r in (('seoul',17),('merjaune',17),('portarthur',15),('weihaiwei',15),('shimonoseki',17))]+[chem(transform(t,L50.intersection(box(119.2,21.7,122.3,25.4))).intersection(v),.4,1)]
# 3.4 : le Shandong et le golfe
d,t,v=fond(L10,113.6,126.6,34.2,41.4,'qing-golfe.webp',.4,1.5,('Huang','Yellow','Hai','Yalu','Liao'))
J['golfe']=dict(d,shandong=chem(transform(t,PRO['Shandong']),.8,4),pts=pt(t,dict(pekin=(116.4,39.9),tianjin=(117.2,39.13),dagu=(117.7,38.98),jiaozhou=(120.2,36.1),portarthur=(121.25,38.81),shandong=(117.6,36.2),weihaiwei=(122.18,37.5),liaodong=(122.6,40.1),xian=(114,34.3))))
# 2.3 : Hong Kong et Kowloon. Boundary Street, limite de 1860 : environ 22,326° N.
d,t,v=fond(L10,113.88,114.42,22.12,22.5,'qing-hongkong.webp',.3,1,(),True)
hk=max(polys(L10.intersection(box(114.1,22.18,114.27,22.295))),key=lambda p:p.area); kw=L10.intersection(box(114.15,22.292,114.2,22.326))
J['hk']=dict(d,ile=chem(transform(t,hk),.2,1),kowloon=chem(transform(t,kw),.1,.3),pts=pt(t,dict(ile=(114.19,22.245),kowloon=(114.17,22.31),continent=(114.1,22.42))))
print('hk',hk.bounds,hk.area,'kow',kw.bounds,kw.area)
# 2.4 : partir au loin
d,t,v=fond(L50,92,298,-22,52,'qing-departs.webp',.5,2)
P=dict(chine=(115.5,23.6),asieSE=(103.8,1.35),californie=(238,37.8),cuba=(277.6,23.1),perou=(282.9,-12))
J['departs']=dict(d,pts=pt(t,P))
def route(*c): return trait(LineString(np.stack(t(*np.array(c,float).T),1)),.01,0)
J['departs']['route']=route((115.5,22.6),(112.5,14),(108,6),(104.6,1.4))+route((117,22.3),(135,29),(165,36),(200,40),(236.5,37.6))
J['departs']['route']+=route((117,21.5),(140,14),(180,2),(230,-8),(281.5,-12.2))
J['departs']['r2']=route((104.2,.8),(100,-10),(92,-18))+route((298,14),(290,19.5),(278.5,23.4))
# fond « asie » de qing.json : la conquête par étapes, terres cédées, provinces
def mk(b):
    T=Transformer.from_crs(4326,'+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',always_xy=True); k=W/(b[2]-b[0])
    def f(x,y,z=None):
        X,Y=T.transform(x,y); return (np.asarray(X)-b[0])*k,(b[3]-np.asarray(Y))*k
    return f
f=mk((-2900000,-2150000,2900000,2550000)); A={}
A['conquete']=[chem(transform(f,at(n,y).intersection(L50)),.5,2.5) for n,y in (('Later Jin Dynasty',1643),('Qing Dynasty',1645),('Qing Dynasty',1650),('Qing Dynasty',1662),('Qing Dynasty',1677),('Qing Dynasty',1683))]
A['dzoungars']=chem(transform(f,at('Dzungar Khanate',1720).intersection(L50)),.8,4)
# Terres passées à la Russie : l’empire de 1859 moins celui de 1860, dans le Nord-Est. On sépare les deux cessions le long de l’Amour (cours simplifié).
q=lambda y:at('Qing Dynasty',y).intersection(L50)
D=max(polys(q(1859).difference(q(1860))),key=lambda p:p.area)
EST=Polygon([(134.9,48.4),(136.1,49.3),(137.1,50.6),(139.0,51.4),(140.3,52.4),(141.3,53.2),(146,53),(146,41),(129.5,41),(130.6,44.8),(133.2,45.3)])
A['oussouri']=chem(transform(f,D.intersection(EST)),.4,2); A['amour']=chem(transform(f,D.difference(EST)),.4,2)
A['prov']={n:chem(transform(f,g),.35,1.5) for n,g in (('Guangxi',PRO['Guangxi']),('cinq',unary_union([PRO[x] for x in ('Shanxi','Shaanxi','Henan','Hebei','Beijing','Tianjin','Shandong')])),('Shanxi',PRO['Shanxi']))}
A['pts']=pt(f,dict(shanhai=(119.78,40.0),nankin=(118.8,32.06),jiading=(121.25,31.38),jiangyin=(120.27,31.9),taiwan=(120.95,23.75),yunnan=(102.7,25.0),xian=(108.94,34.34),dagu=(117.7,38.98),canton=(113.26,23.13),humen=(113.65,22.8),zhenjiang=(119.45,32.2),xiamen=(118.09,24.48),dinghai=(122.1,30.02),guangxi=(108.6,23.8),shanxi=(112.3,37.4),pekin=(116.4,39.9),amour=(127.5,53.2),oussouri=(135.0,46.0),vladivostok=(131.89,43.12),kowloon=(114.17,22.32),changshu=(120.75,31.65),guilin=(110.29,25.28),aigun=(127.49,50.0),shanghai=(121.47,31.23),ili=(81.3,43.9),khalkha=(103,47.5),mongsud=(112,43.2),tarim=(83,39),dzoung=(85,45.3),lhassa=(91.13,29.65),fuzhou=(119.3,26.08),ningbo=(121.55,29.87),henan=(113.6,33.9),shaanxi=(108.9,35.6),shandong=(118.2,36.4),zhili=(115.6,38.6)))
J['A']=A
json.dump(J,open('qing2.json','w'),ensure_ascii=False,separators=(',',':'))
for k in J: print(k,J[k].get('pts'))
