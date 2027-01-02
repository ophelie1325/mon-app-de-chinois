# La République, cours réécrit (2 janvier 2027) : provinces quittant les Qing en 1911, cercles d’étapes, inondation de 1931, plan de Shanghai.
# Sur le fond « asie » (img/histoire/qing-etendue.webp). Provinces : limites d’aujourd’hui, données ouvertes ECharts (paquet npm echarts@4.9.0,
# package/map/json/china.json, à donner en argument). À lancer dans outils/histoire/cartes/ : python3 republique2.py …/china.json
# Dates de 1911 : article « Xinhai revolution » (liste des sources du module). Produit republique2.json.
import json,sys,math
from pyproj import Transformer
from shapely.geometry import Polygon,LineString,MultiPolygon
from shapely.ops import unary_union
def proj(p,b,W=358):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
ASIE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',(-2900000,-2150000,2900000,2550000))
def dec(s,o):   # format compressé d’ECharts
    x,y=o; r=[]
    for i in range(0,len(s),2):
        a,b=ord(s[i])-64,ord(s[i+1])-64; a=(a>>1)^(-(a&1)); b=(b>>1)^(-(b&1)); x+=a; y+=b; r.append((x/1024,y/1024))
    return r
PR={}
for f in json.load(open(sys.argv[1],encoding='utf-8'))['features']:
    g=f['geometry']; C,O=g['coordinates'],g['encodeOffsets']
    if g['type']=='Polygon': C,O=[C],[O]
    PR[f['properties']['name']]=unary_union([Polygon(ASIE(dec(c[0],o[0]))).buffer(0) for c,o in zip(C,O)])
def chem(g,tol=.5,mi=1.2):
    g=g.simplify(tol); o=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon' and p.area>=mi: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(p.exterior.coords)[:-1])+'Z')
    return ''.join(o)
U=lambda *n: chem(unary_union([PR[x].buffer(.15) for x in n]))
E=[['湖北'],['湖南','陕西'],['山西','云南','江西'],['贵州','浙江','江苏','上海'],['广西','安徽','福建','广东','海南','山东'],['四川','重庆']]
tr=[];a=[]
for e in E: a+=e; tr.append(U(*a))
J=dict(p1911=tr,hubei=U('湖北'),sichuan=U('四川','重庆'),nordest=U('辽宁','吉林','黑龙江'),bas=U('江苏','上海','浙江','安徽'),secheresse=U('陕西','甘肃'),shandong=U('山东'))
# Inondation de 1931 : bande le long du Yangtze moyen et inférieur et de la Huai, schématique.
ya=LineString(ASIE([(111.3,30.5),(112.3,30.2),(113.2,29.5),(114.3,30.6),(115.9,29.8),(117.0,30.6),(118.5,31.7),(119.6,32.2),(121.0,31.9)])); hu=LineString(ASIE([(114.8,32.4),(116.2,32.5),(117.4,32.9),(118.5,33.2),(119.3,33.3)]))
J['crue']=chem(unary_union([ya.buffer(5),hu.buffer(4)]),.3)
V=dict(qingdao=(120.38,36.07),xiang=(110.9,25.9),changsha=(112.95,28.2),jiaxing=(120.75,30.75),lanzhou=(103.8,36.05),baoding=(115.48,38.87),huangpu=(113.5,23.08),yudu=(115.41,25.95),yellow=(108.3,38.6),sichuanE=(105.2,30.2),hefei=(117.3,31.9),zhili=(115.0,38.0),xinan=(103.0,26.0),shenyang=(123.43,41.8),hankou=(114.29,30.58),ruoergai=(103.0,33.3))
J['pts']={k:[round(c,1) for c in ASIE([v])[0]] for k,v in V.items()}
MA=[(116.03,25.89),(115.41,25.95),(113.9,25.5),(112.6,25.5),(111.0,25.7),(109.15,26.23),(107.9,27.0),(106.93,27.73),(105.9,28.1),(106.4,27.3),(106.5,26.4),(104.6,25.6),(103.0,25.6),(102.4,26.3),(102.25,26.66),(102.35,28.4),(102.23,29.91),(102.7,30.85),(102.9,32.0),(103.0,33.3),(103.8,34.0),(104.3,34.3),(105.7,35.4),(108.18,36.93)]
J['marche']='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in ASIE(MA))
J['rail']='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in ASIE([(116.4,39.9),(115.48,38.87),(114.48,38.04),(114.35,36.1),(113.65,34.75),(114.02,33.0),(114.27,30.62)]))
# Shanghai vers 1930 : plan simplifié, points relevés en longitude et latitude.
q=lambda L:'M'+'L'.join(f'{(x-121.42)*2387:.1f} {(31.285-y)*2790:.1f}' for x,y in L)
J['shanghai']=dict(
 fleuve=q([(121.447,31.18),(121.47,31.186),(121.495,31.196),(121.507,31.208),(121.507,31.221),(121.4975,31.231),(121.4955,31.240),(121.502,31.2475),(121.52,31.2475),(121.54,31.254),(121.558,31.264),(121.575,31.28)]),
 canal=q([(121.494,31.2445),(121.483,31.243),(121.47,31.241),(121.462,31.247),(121.45,31.245),(121.444,31.24),(121.435,31.245),(121.418,31.236)]),
 inter=q([(121.4935,31.233),(121.47,31.228),(121.443,31.222),(121.443,31.240),(121.45,31.245),(121.462,31.247),(121.47,31.243),(121.485,31.258),(121.50,31.262),(121.556,31.275),(121.556,31.264),(121.54,31.256),(121.52,31.25),(121.50,31.249),(121.4935,31.2445)])+'Z',
 fr=q([(121.4935,31.233),(121.4955,31.2285),(121.483,31.2285),(121.4785,31.222),(121.4785,31.214),(121.465,31.206),(121.45,31.199),(121.437,31.191),(121.431,31.198),(121.436,31.211),(121.443,31.222),(121.47,31.228)])+'Z',
 nankin=q([(121.4925,31.2392),(121.48,31.2365),(121.47,31.2335)]))
json.dump(J,open('republique2.json','w'),ensure_ascii=False)
print({k:(len(v) if isinstance(v,str) else '') for k,v in J.items()},J['pts'])
