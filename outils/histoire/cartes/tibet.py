# Cartes du module « Le Tibet jusqu’en 1950 » (30 décembre 2026). Produit tibet.json et img/histoire/tibet-voisins.webp.
# À lancer depuis un dossier qui contient les couches Natural Earth 1:50m décompressées (naciscdn.org) :
# ne_50m_rivers_lake_centerlines et ne_50m_lakes. Relief : paquet pip basemap-data. Dépendances : pyshp, shapely, pyproj, opencv.
#   python3 <dépôt>/outils/histoire/cartes/tibet.py
# Fond « tibet-voisins » : du Jammu au Sichuan, du bord de l’Inde à Liangzhou. Aucune frontière d’État.
# « empire » : contours de l’Empire tibétain déjà présents dans dynasties.json (Cliopatria), isolés : le seul contour qui contient Lhassa.
# Les flèches et les routes sont schématiques : elles relient des lieux connus, elles ne suivent pas un tracé exact.
import json, os, re, math, numpy as np, cv2, shapefile
from PIL import Image; Image.MAX_IMAGE_PIXELS = None
from pyproj import Transformer
from shapely.geometry import shape, box, LineString, Point, Polygon
from shapely.ops import unary_union, linemerge
I = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(os.path.dirname(I)))
CRS = '+proj=aea +lat_1=27 +lat_2=38 +lat_0=32 +lon_0=90'; B = (-1580000, -830000, 1490000, 870000); W = 358; K = (B[2] - B[0]) / W; H = round((B[3] - B[1]) / K)
T = Transformer.from_crs(4326, CRS, always_xy=True)
def f(c): return [((x - B[0]) / K, (B[3] - y) / K) for x, y in (T.transform(*q[:2]) for q in c)]
TA = Transformer.from_crs(4326, '+proj=aea +lat_1=25 +lat_2=47 +lat_0=36 +lon_0=105', always_xy=True)
def a(c): return [((x + 2900000) * 358 / 5800000, (2550000 - y) * 358 / 5800000) for x, y in (TA.transform(*q[:2]) for q in c)]
win = box(-4, -4, W + 4, H + 4)
def L(g):
    o = ''
    for l in getattr(g, 'geoms', [g]):
        if l.geom_type == 'LineString' and l.length > 3: o += 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in l.coords)
    return o
def P(g):
    return ''.join('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in list(p.exterior.coords)[:-1]) + 'Z' for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon')
riv = [(s.record.as_dict(), shape(s.shape)) for s in shapefile.Reader('ne_50m_rivers_lake_centerlines.shp').iterShapeRecords() if s.shape.shapeType]
NOMS = ['Indus', 'Shiquan', 'Sutlej', 'Ganges', 'Huang', 'Chang Jiang', 'Jinsha', 'Tongtian', 'Tuotuo', 'Lancang', 'Za', 'Nu', 'Maquan', 'Yarlung', 'Dihang', 'Brahmaputra', 'Yalong', 'Dadu', 'Min', 'Chenab']
def lignes(g): return [l for l in getattr(g, 'geoms', [g])]
eau = [LineString(f(l.coords)).simplify(.35).intersection(win) for d, g in riv if d['name'] in NOMS for l in lignes(g) if g.intersects(box(68, 22, 110, 42))]
eau = ''.join(L(x) for x in eau if not x.is_empty)
for s in shapefile.Reader('ne_50m_lakes.shp').iterShapeRecords():
    g = shape(s.shape)
    if g.intersects(box(78, 28, 104, 39)):
        for p in getattr(g, 'geoms', [g]):
            q = Polygon(f(p.exterior.coords)).simplify(.25)
            if q.area > 2 and q.within(win): eau += P(q)
# Le haut Yangtze (Jinsha) entre le Kham de l’Ouest et le Kham de l’Est : la ligne de 1932.
j = [LineString(f(l.intersection(box(96, 28.6, 100, 32.6)).coords)).simplify(.3) for d, g in riv if d['name'] in ('Jinsha', 'Tongtian') for l in lignes(g) if l.intersection(box(96, 28.6, 100, 32.6)).geom_type == 'LineString' and not l.intersection(box(96, 28.6, 100, 32.6)).is_empty]
V = dict(lhassa=(91.13, 29.65), baishiya=(102.57, 35.45), nwya=(88.8, 31.48), yarlung=(91.78, 29.05), shigatse=(88.88, 29.27), gyantse=(89.6, 28.92), sakya=(88.02, 28.9), liangzhou=(102.64, 37.93), xining=(101.77, 36.62), samye=(91.5, 29.33),
  derge=(98.58, 31.81), nangchen=(96.48, 32.2), batang=(99.1, 30.0), nyarong=(100.31, 30.94), labrang=(102.51, 35.2), chengdu=(104.06, 30.66), chamdo=(97.17, 31.14), yaan=(103.0, 29.98), kangding=(101.96, 30.05), leh=(77.58, 34.16), jammu=(74.86, 32.73), katmandou=(85.32, 27.72), siliguri=(88.43, 26.72), guru=(89.28, 28.09), purang=(81.18, 30.29), gartok=(80.35, 31.75), kumbum=(101.57, 36.49), songzhou=(103.6, 32.64), changtang=(86.5, 33.2), kham=(98.6, 30.5), amdo=(100.2, 34.4), everest=(86.92, 27.99))
pts = {k: [round(c, 1) for c in f([v])[0]] for k, v in V.items()}
pA = {k: [round(c, 1) for c in a([v])[0]] for k, v in {**V, 'ili': (82.5, 44.0), 'kachgar': (76, 39.5), 'changan': (108.94, 34.34), 'pekin': (116.4, 39.9), 'tarim': (82.5, 39.2), 'zhangzhung': (81.2, 31.5), 'koukounor': (100.2, 36.9)}.items()}
def tube(p, l): return LineString(p).buffer(l, cap_style='round', join_style='round', quad_segs=3).simplify(.1)
def fleche(p, l, t=3.4):
    """Une flèche pleine le long de la ligne p : corps de demi-largeur l, pointe au bout."""
    q = LineString(p); n = q.length; c = q.interpolate(n - t * l * 1.6); e = q.interpolate(n); u = math.atan2(e.y - c.y, e.x - c.x)
    from shapely.ops import substring
    pt = Polygon([(e.x, e.y), (c.x + t * l * math.cos(u + math.pi / 2), c.y + t * l * math.sin(u + math.pi / 2)), (c.x + t * l * math.cos(u - math.pi / 2), c.y + t * l * math.sin(u - math.pi / 2))])
    return unary_union([substring(q, 0, n - t * l * 1.5).buffer(l, cap_style='flat', join_style='round', quad_segs=3), pt]).simplify(.08)
rond = lambda c, r: Point(c).buffer(r, quad_segs=6)
F = lambda *k: f([V.get(x, x) if isinstance(x, str) else x for x in k]); A = lambda *k: a([V.get(x, x) if isinstance(x, str) else x for x in k])
def arc(p, c):
    """Deux points, courbés de c (part de la distance), à gauche si c > 0."""
    (x, y), (u, v) = p[0], p[-1]; m = ((x + u) / 2 + (v - y) * c, (y + v) / 2 - (u - x) * c)
    return [((1 - s) ** 2 * x + 2 * s * (1 - s) * m[0] + s * s * u, (1 - s) ** 2 * y + 2 * s * (1 - s) * m[1] + s * s * v) for s in [i / 14 for i in range(15)]]
court = lambda p, d0, d1: [LineString(p).interpolate(d0 + (LineString(p).length - d0 - d1) * i / 14).coords[0] for i in range(15)]
# 4.1 : le thé ; l’armée des Dogras ; la contre-attaque ; le Népal ; l’armée britannique jusqu’à Guru, puis à Lhassa.
the = [LineString(F('yaan', 'kangding', 'batang', 'chamdo', (94.5, 30.6), 'lhassa'))]
voisins = [tube(the[0].coords, 1.1), fleche(court(arc(F('leh', 'purang'), -.12), 4, 3), 1.6), fleche(court(arc(F('purang', 'leh'), -.12), 4, 4), 1.6), fleche(court(arc(F('katmandou', (87.4, 28.7)), .1), 3, 1), 1.6),
  fleche(court(arc(F('siliguri', 'guru'), .12), 1, 2.5), 1.4), fleche(court(F('siliguri', 'guru', 'gyantse', 'lhassa'), 1, 3.5), 1.4)]
# 2.3 : 1717, 1720, 1728, 1750, 1791, 1793, sur le fond « asie ».
etapes = [fleche(court(arc(A((82.5, 44.0), 'lhassa'), .16), 5, 5), 1.7), unary_union([fleche(court(arc(A('xining', 'lhassa'), .08), 4, 5), 1.7), fleche(court(arc(A('chengdu', 'lhassa'), -.1), 4, 5), 1.7)]), rond(pA['lhassa'], 7), rond(pA['lhassa'], 7), fleche(court(arc(A('katmandou', 'shigatse'), .12), 3, 3), 1.5), rond(pA['lhassa'], 7)]
D = json.load(open(os.path.join(I, 'dynasties.json'), encoding='utf-8')); LH = Point(D['dA']['lhassa']); emp = {}
for y, p in D['tang'].items():
    q = [m for m in re.findall(r'M[^Z]*Z', p) if Polygon([tuple(map(float, c.split())) for c in m[1:-1].split('L')]).contains(LH)]; assert len(q) == 1, y; emp[y] = q[0]
json.dump(dict(vb=f'0 0 {W} {H}', eau=eau, jinsha=''.join(L(x) for x in j), pts=pts, pA=pA, voisins=[P(x) for x in voisins], etapes=[P(x) for x in etapes], empire=emp), open(os.path.join(I, 'tibet.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
import mpl_toolkits.basemap_data as bd
N = np.asarray(Image.open(os.path.join(list(bd.__path__)[0], 'shadedrelief.jpg')).convert('RGB')); RH, RW = N.shape[:2]; s = 3
X, Y = np.meshgrid((np.arange(W * s) + .5) / s, (np.arange(H * s) + .5) / s); lo, la = Transformer.from_crs(CRS, 4326, always_xy=True).transform(B[0] + X * K, B[3] - Y * K)
x0 = RW // 2; im = cv2.remap(N[:, x0:x0 + RW // 3], ((lo + 180) / 360 * RW - .5 - x0).astype(np.float32), ((90 - la) / 180 * RH - .5).astype(np.float32), cv2.INTER_CUBIC).astype(np.float32)
g = im.mean(2, keepdims=True); im = np.clip((g + (im - g) * .62 - 128) * 1.1 + 150, 0, 255) * np.array([1, .985, .93])
Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(os.path.join(R, 'img/histoire/tibet-voisins.webp'), quality=78)
print(H, len(eau), pts, [len(P(x)) for x in voisins + etapes], len(j))
