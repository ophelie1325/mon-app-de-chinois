# Source des tracés : télécharger cliopatria.geojson et les couches Natural Earth 1:50m dans x/ et ., puis lancer.
import json,warnings; warnings.filterwarnings('ignore')
from shapely.geometry import shape,box,Polygon,LineString
from shapely.ops import unary_union
from pyproj import Transformer
D=json.load(open('x/cliopatria.geojson'))['features']
def at(n,y): return unary_union([shape(f['geometry']).buffer(0) for f in D if f['properties']['Name']==n and f['properties']['FromYear']<=y<=f['properties']['ToYear']])
land=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('ne_50m_land.geojson'))['features']])
riv=json.load(open('ne_50m_rivers_lake_centerlines.geojson'))['features']
def rv(ns): return unary_union([shape(f['geometry']) for f in riv if str(f['properties'].get('name_en') or f['properties'].get('name')) in ns])
def mk(proj,b,W):
    T=Transformer.from_crs(4326,proj,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
def P(g,f,tol,mi):
    o=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon': continue
        q=Polygon(f(p.exterior.coords)).simplify(tol)
        if q.is_empty or q.area<mi or q.geom_type!='Polygon': continue
        o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(q.exterior.coords)[:-1])+'Z')
    return ''.join(o)
def L(g,f,tol):
    o=[]
    for l in getattr(g,'geoms',[g]):
        q=LineString(f(l.coords)).simplify(tol)
        if q.length>2: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q.coords))
    return ''.join(o)
f=mk("+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105",(-2900000,-2150000,2900000,2550000),358)
A=dict(land=P(land.intersection(box(58,8,152,64)),f,.5,2.5),riv=L(rv(['Yangtze','Yellow','Huang','Tongtian']),f,.5))
l2=land
A['steps']={y:P(at('Later Jin Dynasty' if y<1645 else 'Qing Dynasty',y).intersection(l2),f,.6,2.5) for y in (1637,1645,1683,1697,1760,1800)}
g=mk("+proj=aea +lat_1=5 +lat_2=35 +lat_0=22 +lon_0=104",(-2000000,-2350000,2450000,2150000),358)
B=dict(land=P(land.intersection(box(70,-6,142,50)),g,.45,3),riv=L(rv(['Yangtze','Yellow','Huang','Tongtian']),g,.4))
sea=[(88.1,21.6),(89,18),(92,12),(94.8,7),(98,4.9),(101,2.6),(103.2,1.15),(104.6,1.4),(106.5,5),(110,11),(113,17),(113.9,21.8)]
B['sea']='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in g(sea))
json.dump(dict(A=A,B=B),open('m2.json','w'))
print(len(A['land']),len(B['land']),{k:len(v) for k,v in A['steps'].items()})
A['riv']=L(rv(['Yangtze','Yellow','Huang','Tongtian','Tuotuo','Amur','Ergun','Xi','Xun']),f,.5)
B['riv']=L(rv(['Yangtze','Yellow','Huang','Tongtian','Tuotuo','Ganges','Mekong','Xi','Xun']),g,.4)
json.dump(dict(A=A,B=B),open('m2.json','w'))
q=lambda F,o:{k:[round(c,1) for c in F([v])[0]] for k,v in o.items()}
print('A',q(f,{'jauneN':(108.5,41),'jauneS':(116,36.3),'yz':(106.5,29.6),'yzE':(114.5,30.4),'amurN':(126,51.5),'tibet':(88,33.5),'gobi':(105,43.5),'tarim':(83,39),'xi':(108,23.3)}))
print('B',q(g,{'yz':(106.5,29.6),'yzE':(114.5,30.4),'xi':(109.5,23.4),'mek':(105,15),'gange':(86,25.4),'yz2':(111,30.2)}))
