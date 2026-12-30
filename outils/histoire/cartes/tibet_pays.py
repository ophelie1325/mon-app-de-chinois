import json,glob,numpy as np,cv2,base64
from shapely.geometry import shape,box,Polygon,MultiPolygon
from shapely.ops import unary_union,transform
from pyproj import Transformer
E4=glob.glob('x_echarts-4*')[0]+'/package/map/json/province/'
def dec(s,o,sc=1024):
    r=[];px,py=o
    for i in range(0,len(s),2):
        x=ord(s[i])-64;y=ord(s[i+1])-64
        x=(x>>1)^(-(x&1));y=(y>>1)^(-(y&1));px+=x;py+=y;r.append((px/sc,py/sc))
    return r
def geo(f,enc):
    g=f['geometry']
    if not enc: return shape(g).buffer(0)
    P=[]
    if g['type']=='Polygon': 
        P=[[dec(c,o) for c,o in zip(g['coordinates'],g['encodeOffsets'])]]
    else: P=[[dec(c,o) for c,o in zip(cs,os)] for cs,os in zip(g['coordinates'],g['encodeOffsets'])]
    return unary_union([Polygon(p[0],[h for h in p[1:]]).buffer(0) for p in P])
def prov(p):
    d=json.load(open(E4+p+'.json'));out={}
    for f in d['features']:
        n=f['properties']['name'];g=geo(f,d.get('UTF8Encoding'));out[n]=out[n].union(g) if n in out else g
    return out
P={k:prov(k) for k in['xizang','qinghai','sichuan','gansu','yunnan']}
def comte(pat):
    d=json.load(open(glob.glob('x_echarts-china*/package/src/'+pat)[0]))
    fs=d['features'] if 'features' in d else [d]
    print(pat,len(fs),[f.get('properties',{}).get('name') for f in fs][:3])
    return unary_union([geo(f,d.get('UTF8Encoding')) for f in fs])
muli=comte('四川/*/木里*.geojson');tz=comte('甘肃/*/天祝*.geojson')
# frontière de fait : Natural Earth 1:50m
t=json.load(open('wa/package/countries-50m.json'));sx,sy=t['transform']['scale'];tx,ty=t['transform']['translate']
arcs=[]
for a in t['arcs']:
    x=y=0;r=[]
    for dx,dy in a: x+=dx;y+=dy;r.append((x*sx+tx,y*sy+ty))
    arcs.append(r)
def ring(ix):
    r=[]
    for i in ix:
        a=arcs[i] if i>=0 else arcs[~i][::-1]; r+=a if not r else a[1:]
    return r
C={}
for g in t['objects']['countries']['geometries']:
    ps=[g['arcs']] if g['type']=='Polygon' else g['arcs']
    C[g['properties']['name']]=unary_union([Polygon(ring(p[0]),[ring(h) for h in p[1:]]).buffer(0) for p in ps])
inde=unary_union([C['India'],C['Nepal'],C['Bhutan'],C['Myanmar']])
AR=box(91.3,26,97.6,30)
L=[('拉萨市','Lhassa','Lāsà','xizang','U'),('日喀则市','Shigatsé','Rìkāzé','xizang','U'),('山南市','Lhokha','Shānnán','xizang','U'),('林芝市','Nyingtri','Línzhī','xizang','U'),('那曲地区','Nagchu','Nàqū','xizang','U'),('阿里地区','Ngari','Ālǐ','xizang','U'),('昌都市','Chamdo','Chāngdū','xizang','K'),
('玉树藏族自治州','Yushu','Yùshù','qinghai','K'),('果洛藏族自治州','Golog','Guǒluò','qinghai','A'),('海西蒙古族藏族自治州','Haixi','Hǎixī','qinghai','A'),('海北藏族自治州','Haibei','Hǎiběi','qinghai','A'),('海南藏族自治州','Hainan','Hǎinán','qinghai','A'),('黄南藏族自治州','Huangnan','Huángnán','qinghai','A'),
('甘孜藏族自治州','Garzê','Gānzī','sichuan','K'),('阿坝藏族羌族自治州','Ngawa','Ābà','sichuan','A'),('甘南藏族自治州','Gannan','Gānnán','gansu','A'),('迪庆藏族自治州','Dêqên','Díqìng','yunnan','K')]
crs='+proj=aea +lat_1=28 +lat_2=38 +lat_0=33 +lon_0=91';T=Transformer.from_crs(4326,crs,always_xy=True)
W=720;b=(-1290000,-900000,1290000,870000);k=(b[2]-b[0])/W;H=round((b[3]-b[1])/k)
pr=lambda g:transform(lambda x,y,z=None:((np.array(T.transform(x,y)[0])-b[0])/k,(b[3]-np.array(T.transform(x,y)[1]))/k),g)
win=box(-20,-20,W+20,H+20)
def path(g,tol=.7):
    g=g.simplify(tol).intersection(win);o=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon' or p.area<6: continue
        for r in [p.exterior,*p.interiors]:
            c=[(round(x,1),round(y,1)) for x,y in r.coords][:-1]; o+='M'+'L'.join(f'{x:g} {y:g}' for x,y in c)+'Z'
    return o
Z=[]
for hz,fr,py,p,pays in L: Z.append([hz,fr,py,p,pays,P[p][hz]])
Z.append(['木里藏族自治县','Muli','Mùlǐ','sichuan','K',muli]);Z.append(['天祝藏族自治县','Pari (Tianzhu)','Tiānzhù','gansu','A',tz])
rat_off=unary_union([z[5] for z in Z if z[3]=='xizang']).buffer(.01).buffer(-.01)
claim=rat_off.intersection(C['India']).intersection(AR).buffer(-.03).buffer(.03)
for z in Z:
    if z[3]=='xizang': z[5]=z[5].difference(inde)
# simplification commune (pas de trous entre voisins)
import topojson as tp

G=[pr(z[5]).intersection(win).buffer(0) for z in Z]
for i in range(len(G)):
    for j in range(i): G[i]=G[i].difference(G[j])
rat=unary_union([g for g,z in zip(G,Z) if z[3]=='xizang']).buffer(.8).buffer(-.8)
pays={q:unary_union([g for g,z in zip(G,Z) if z[4]==q]).buffer(.8).buffer(-.8) for q in 'UKA'}
aire=lambda g:g.area*k*k/1e6
print('RAT km2',aire(rat),'total',aire(unary_union(G)),'revendiqué',aire(pr(claim)))
def pt(lo,la): x,y=T.transform(lo,la);return[round((x-b[0])/k,1),round((b[3]-y)/k,1)]
V={n:pt(*c) for n,c in dict(Lhassa=(91.13,29.65),Xining=(101.77,36.62),Chengdu=(104.06,30.66)).items()}
prov_l={}
for p in['qinghai','sichuan','gansu','yunnan']:
    prov_l[p]=path(pr(unary_union(list(P[p].values()))),.8)
out=dict(W=W,H=H,rat=path(rat,.5),claim=path(pr(claim),.6),prov=prov_l,pays={q:path(g,.5) for q,g in pays.items()},V=V,
 Z=[dict(hz=z[0],fr=z[1],py=z[2],p=z[3],q=z[4],d=path(g,.5),c=[round(v,1) for v in g.representative_point().coords[0]]) for z,g in zip(Z,G)])
json.dump(out,open('carte.json','w'),ensure_ascii=False,separators=(',',':'))
from PIL import Image;Image.MAX_IMAGE_PIXELS=None
R=np.asarray(Image.open('/usr/local/lib/python3.13/dist-packages/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB'));RH,RW=R.shape[:2]
s=2;X,Y=np.meshgrid((np.arange(W*s)+.5)/s,(np.arange(H*s)+.5)/s)
lo,la=Transformer.from_crs(crs,4326,always_xy=True).transform(b[0]+X*k,b[3]-Y*k)
x0,y0=RW//2,0
sub=R[:, x0:x0+RW//3]
im=cv2.remap(sub,((lo+180)/360*RW-.5-x0).astype(np.float32),((90-la)/180*RH-.5).astype(np.float32),cv2.INTER_CUBIC).astype(np.float32)
g=im.mean(2,keepdims=True);im=np.clip((g+(im-g)*.35-128)*.75+178,0,255)*np.array([1,.985,.93])
Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save('relief.webp',quality=62)
import os;print(H,os.path.getsize('relief.webp'),os.path.getsize('carte.json'),V,[(z['fr'],z['c'],len(z['d'])) for z in out['Z']])
