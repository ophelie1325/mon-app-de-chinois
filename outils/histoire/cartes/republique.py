# Lieux et tracés schématiques de la période « République et révolution » (1911-1978), sur les fonds existants :
# « asie » (P. asie()), « plaine » et « ports » (Chine du Sud et Taïwan). Pas de frontières : Cliopatria n’est pas dans le périmètre de la tâche.
# Produit republique.json. À lancer dans outils/histoire/cartes/.
import json
from pyproj import Transformer
def proj(p,b,W=358):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda c:[((x-b[0])*k,(b[3]-y)*k) for x,y in (T.transform(*q[:2]) for q in c)]
ASIE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',(-2900000,-2150000,2900000,2550000))
PLAINE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=34 +lon_0=111',(-1250000,-1200000,1250000,1050000))
PORTS=proj('+proj=aea +lat_1=5 +lat_2=35 +lat_0=22 +lon_0=104',(-2000000,-2350000,2450000,2150000))
OCEAN=lambda c:[((x-33)*358/94,(42-y)*358/94) for x,y in c]   # fond « ocean » de ming.py, projection équirectangulaire
V=dict(wuchang=(114.30,30.54),wuhan=(114.29,30.58),pekin=(116.4,39.9),shanghai=(121.47,31.23),nankin=(118.78,32.05),canton=(113.26,23.13),shenyang=(123.43,41.8),chengdu=(104.07,30.66),chongqing=(106.55,29.56),
 dingxian=(114.99,38.52),zouping=(117.74,36.86),haifeng=(115.32,22.97),kaixiangong=(120.5,31.0),guangdong=(114.6,23.7),
 jinggang=(114.17,26.57),ruijin=(116.03,25.89),zunyi=(106.93,27.73),luding=(102.23,29.91),neiges=(102.7,30.85),marais=(103.0,33.3),wuqi=(108.18,36.93),yanan=(109.49,36.6),
 xian=(108.94,34.34),lugou=(116.21,39.85),tianjin=(117.2,39.13),harbin=(126.63,45.75),kunming=(102.72,25.04),lashio=(97.75,22.93),yichang=(111.29,30.69),huayuankou=(113.69,34.9),henan=(113.6,33.9),huaihai=(117.18,34.26),jinzhou=(121.13,41.1),taiwan=(121.0,23.8),taipei=(121.56,25.04),kinmen=(118.33,24.45),
 yalu=(124.38,40.12),tangshan=(118.18,39.63),lushan=(115.98,29.56),anhui=(117.2,31.9),sichuan=(104.6,30.6),gansu=(104.0,35.9),heilongjiang=(128.5,47.5),yunnan=(101.2,23.2),oussouri=(133.84,46.48),lhassa=(91.13,29.65),fujian=(117.9,26.0),
 pyongyang=(125.75,39.02),seoul=(126.98,37.57),bandung=(107.61,-6.92),dar=(39.28,-6.82))
q=lambda F,o:{k:[round(c,1) for c in F([v])[0]] for k,v in o.items()}
D=lambda F,*L:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in F(L))
J=dict(pA=q(ASIE,V),pP=q(PLAINE,V),pB=q(PORTS,V),pO=q(OCEAN,dict(bandung=V['bandung'],dar=V['dar'],pekin=V['pekin'])))
# La voie ferrée Pékin-Hankou, de ville en ville.
J['rail']=D(PLAINE,(116.4,39.9),(115.48,38.87),(114.48,38.04),(114.5,36.6),(114.35,36.1),(113.65,34.75),(114.02,33.0),(114.07,32.13),(114.27,30.62))
# La Longue Marche de l’armée partie du Jiangxi, de place en place : Ruijin, Yudu, sud du Hunan, passage du Xiang, Liping, Zunyi, nord du Yunnan, Huili, Luding, montagnes, marais, Hadapu, Wuqi.
J['marche']=D(PLAINE,(116.03,25.89),(115.41,25.95),(113.9,25.5),(112.6,25.5),(111.0,25.7),(109.15,26.23),(107.9,27.0),(106.93,27.73),(105.9,28.1),(106.4,27.3),(106.5,26.4),(104.6,25.6),(103.0,25.6),(102.4,26.3),(102.25,26.66),(102.35,28.4),(102.23,29.91),(102.7,30.85),(102.9,32.0),(103.0,33.3),(103.8,34.0),(104.3,34.3),(105.7,35.4),(108.18,36.93))
# Expédition du Nord : de Canton au Yangtze, puis Pékin.
J['nord']=D(ASIE,(113.26,23.13),(112.95,28.2),(114.3,30.55),(118.78,32.05),(117.2,34.26),(116.4,39.9))
# Le gouvernement remonte le Yangtze ; la route de Birmanie ; la marche des étudiants (route de Changsha à Kunming).
J['yangtze']=D(ASIE,(118.78,32.05),(117.0,30.5),(114.29,30.58),(112.24,30.33),(111.29,30.69),(109.5,31.0),(108.4,30.8),(106.55,29.56))
J['birmanie']=D(ASIE,(102.72,25.04),(100.2,25.6),(99.2,25.1),(98.6,24.4),(97.75,22.93))
J['lianda']=D(ASIE,(116.4,39.9),(114.5,36.6),(114.29,30.58),(112.95,28.2),(109.7,27.4),(106.7,26.6),(102.72,25.04))
json.dump(J,open('republique.json','w'),ensure_ascii=False)
for k in ('pA','pP','pB','pO'): print(k,J[k])
