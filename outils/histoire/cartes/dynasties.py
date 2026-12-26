# Tracés des Tang, des Song et de leurs voisins, et des Mongols (fond « asie » des Qing).
# À lancer dans un dossier qui contient x/cliopatria.geojson et ne_50m_land.geojson (Natural Earth).
# Contours comparés au texte et aux capitales le 26 décembre 2026.
# Tang : la base laisse Gaochang aux Turcs jusqu’en 656 (640 dans le texte) ; dates prises avant et après.
# Écarté : 1126 à 1138, où la base laisse Kaifeng aux Song (la ville tombe en janvier 1127).
# Écarté : 1234 et 1235, où la base garde les Jin (détruits en 1234). Dali ne passe aux Mongols qu’en 1260 (1253 dans le texte).
# Les Yuan y comprennent la Corée, restée un royaume : c’est dit sous la carte.
# Produit dynasties.json.
import json,warnings; warnings.filterwarnings('ignore')
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
from pyproj import Transformer
def proj(p,b,W):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
ASIE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',(-2900000,-2150000,2900000,2550000),358)
PLAINE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=34 +lon_0=111',(-1250000,-1200000,1250000,1050000),358)
OUEST=proj('+proj=aea +lat_1=30 +lat_2=43 +lat_0=37 +lon_0=90',(-2250000,-900000,2150000,1100000),358)
def polys(g):
    return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon'] if g.geom_type!='GeometryCollection' else [q for x in g.geoms for q in polys(x)]
def P(g,f,H,tol=.6,mi=2.5):
    o=[]
    for p in polys(g):
        for q in polys(Polygon(f(p.exterior.coords)).buffer(0).intersection(box(-6,-6,364,H+6)).simplify(tol)):
            if q.area>=mi: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(q.exterior.coords)[:-1])+'Z')
    return ''.join(o)
D=json.load(open('x/cliopatria.geojson'))['features']
land=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('ne_50m_land.geojson'))['features']]).intersection(box(40,-5,170,75))
def at(n,y):
    G=[shape(f['geometry']).buffer(0) for f in D if f['properties']['Name']==n and f['properties']['FromYear']<=y<=f['properties']['ToYear']]
    assert G,(n,y); return unary_union(G).intersection(land)
SETS={'tang':{626:['Tang Dynasty','Tibetan Empire'],634:['Tang Dynasty','Tibetan Empire'],662:['Tang Dynasty','Tibetan Empire'],751:['Tang Dynasty','Tibetan Empire'],763:['Tang Dynasty','Tibetan Empire'],822:['Tang Dynasty','Tibetan Empire']},
 'song':{965:['Northern Song','Liao Dynasty'],985:['Northern Song','Liao Dynasty'],1050:['Northern Song','Liao Dynasty','Western Xia'],1142:['Southern Song','Great Jin','Western Xia'],1230:['Southern Song','Great Jin'],1240:['Southern Song']},
 'yuan':{1206:['Mongol Empire'],1227:['Mongol Empire'],1240:['Mongol Empire'],1260:['Mongol Empire'],1279:['Mongol Empire'],1330:['Yuan Dynasty']}}
J={k:{y:''.join(P(at(n,y),ASIE,290) for n in N) for y,N in s.items()} for k,s in SETS.items()}
q=lambda F,o:{k:[round(c,1) for c in F([v])[0]] for k,v in o.items()}
V=dict(xian=(108.94,34.34),luoyang=(112.45,34.67),hangzhou=(120.16,30.27),pekin=(116.4,39.9),kaifeng=(114.35,34.8),gaochang=(89.53,42.85),koutcha=(82.96,41.72),lhassa=(91.13,29.65),talas=(71.38,42.52),tachkent=(69.24,41.3),samarcande=(66.97,39.65),
 pyongyang=(125.75,39.02),karakorum=(102.84,47.2),nara=(135.8,34.68),kyoto=(135.77,35.01),dunhuang=(94.66,40.14),canton=(113.26,23.13),chengdu=(104.07,30.66),yangzhou=(119.43,32.39),quanzhou=(118.6,24.9),jingdezhen=(117.2,29.27),longquan=(119.14,28.08),yingxian=(113.18,39.57),chanyuan=(115.03,35.76),yinchuan=(106.23,38.47),shangjing=(119.4,43.97),
 tongguan=(110.25,34.6),xiangyang=(112.14,32.02),shangdu=(116.18,42.36),dali=(100.2,25.6),yamen=(113.07,22.25),bachdang=(106.7,20.9),sakya=(88.02,28.9),orkhon=(102.8,47.5),liaodong=(123.17,41.27),hainan=(109.7,19.2),shandong=(117.5,36.2),pi=(114.3,34.8),boukhara=(64.42,39.77),hakata=(130.4,33.6),java=(112.7,-7.2),lingnan=(110,23))
J['dA']=q(ASIE,V); J['dP']=q(PLAINE,V); J['dO']=q(OUEST,V)
# Le Grand Canal des Sui : tracé schématique, de ville en ville.
c=lambda *L:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in PLAINE(L))
J['canal']=c((112.45,34.67),(113.3,34.9),(114.35,34.8),(115.65,34.4),(116.9,33.6),(118.5,33.0),(119.1,33.5),(119.43,32.39),(119.45,32.2),(120.3,31.55),(120.6,31.3),(120.16,30.27))+c((113.3,34.9),(114.2,35.45),(115.2,36.4),(116.2,37.4),(116.85,38.3),(117.1,39.1),(116.4,39.9))
json.dump(J,open('dynasties.json','w'),ensure_ascii=False)
print({k:len(str(v)) for k,v in J.items()}); print(J['dA']); print(J['dP']); print(J['dO'])
