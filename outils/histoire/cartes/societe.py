# Lieux des modules de Société (Religions, Femmes), sur les fonds « asie » et « plaine ». Pas de frontières ni de tracés.
# Produit societe.json. À lancer dans outils/histoire/cartes/.
import json
from pyproj import Transformer
def proj(p,b,W=358):
    T=Transformer.from_crs(4326,p,always_xy=True); k=W/(b[2]-b[0])
    return lambda v:[round((T.transform(*v)[0]-b[0])*k,1),round((b[3]-T.transform(*v)[1])*k,1)]
ASIE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105',(-2900000,-2150000,2900000,2550000))
PLAINE=proj('+proj=aea +lat_1=25 +lat_2=47 +lat_0=34 +lon_0=111',(-1250000,-1200000,1250000,1050000))
V=dict(kashgar=(75.99,39.47),turfan=(89.19,42.95),kaifeng=(114.35,34.8),caoan=(118.53,24.77),meizhou=(119.13,25.09),
 shimao=(110.33,38.57),guangrao=(118.40,37.05),jiangyong=(111.34,25.27),shunde=(113.29,22.8),shexian=(118.42,29.86),hainan=(109.7,19.2),songjiang=(121.23,31.03))
json.dump(dict(pA={k:ASIE(v) for k,v in V.items()},pP={k:PLAINE(v) for k,v in V.items()}),open('societe.json','w'))
