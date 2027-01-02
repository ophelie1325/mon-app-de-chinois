# La justice (2 janvier 2027) : lieux des affaires et provinces, sur le fond « asie » (img/histoire/qing-etendue.webp).
# Provinces : limites d’aujourd’hui, données ouvertes ECharts (paquet npm echarts@4.9.0, map/json/china.json, à donner en argument).
# Coordonnées : longitude et latitude des lieux. À lancer dans outils/histoire/cartes/ : python3 justice.py …/china.json
import json,sys
from pyproj import Transformer
from shapely.geometry import Polygon
from shapely.ops import unary_union
def proj(p,b,W=358):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
ASIE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',(-2900000,-2150000,2900000,2550000))
def dec(s,o):
    x,y=o; r=[]
    for i in range(0,len(s),2):
        a,b=ord(s[i])-64,ord(s[i+1])-64; a=(a>>1)^(-(a&1)); b=(b>>1)^(-(b&1)); x+=a; y+=b; r.append((x/1024,y/1024))
    return r
PR={}
for f in json.load(open(sys.argv[1],encoding='utf-8'))['features']:
    g=f['geometry']; C,O=g['coordinates'],g['encodeOffsets']
    if g['type']=='Polygon': C,O=[C],[O]
    PR[f['properties']['name']]=unary_union([Polygon(ASIE(dec(c[0],o[0]))).buffer(0) for c,o in zip(C,O)])
def chem(g,tol=.25,mi=.3):
    g=g.simplify(tol); o=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon' and p.area>=mi: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(p.exterior.coords)[:-1])+'Z')
    return ''.join(o)
J=dict(zhejiang=chem(PR['浙江']),hebei=chem(PR['河北']),heilongjiang=chem(PR['黑龙江']),shandong=chem(PR['山东']),henan=chem(PR['河南']))
V=dict(fengqiao=(120.38,29.80),nianzishan=(122.89,47.52),cangnan=(120.43,27.52),hangzhou=(120.16,30.25),pekin=(116.40,39.90),canton=(113.26,23.13),shijiazhuang=(114.51,38.04),jinan=(117.00,36.65),
 hebei=(114.9,37.3),zhejiang=(119.9,29.0),heilongjiang=(128.0,47.6),shandong=(118.6,36.2))
J['pts']={k:[round(c,1) for c in ASIE([v])[0]] for k,v in V.items()}
json.dump(J,open('justice.json','w'),ensure_ascii=False); print({k:len(v) for k,v in J.items()},J['pts'])
