# Cartes du module « Le Tibet depuis 1950 » (31 décembre 2026). Produit tibet2.json, img/histoire/tibet-colorado.webp et img/histoire/tibet-exil.webp.
# À lancer avec, en argument, le fichier land-50m.json du paquet npm world-atlas (Natural Earth 1:50m).
# Relief : paquet pip basemap-data. Dépendances : numpy, opencv, shapely, pyproj, pillow.
# Lieux et flèches sur le fond « tibet-voisins » : même projection que cartes/tibet.py. Aucune frontière d’État.
# Les flèches sont SCHÉMATIQUES : elles relient des lieux connus, elles ne suivent pas un tracé exact.
import json, os, sys, math, numpy as np, cv2
from PIL import Image; Image.MAX_IMAGE_PIXELS = None
from pyproj import Transformer
from shapely.geometry import box, LineString, Point, Polygon
from shapely.ops import unary_union, substring
I = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(os.path.dirname(I))); W = 358
import mpl_toolkits.basemap_data as bd
N = np.asarray(Image.open(os.path.join(list(bd.__path__)[0], 'shadedrelief.jpg')).convert('RGB')); h, w = N.shape[:2]
# ---- terres
t = json.load(open(sys.argv[1])); (sx, sy), (tx, ty) = t['transform']['scale'], t['transform']['translate']; arcs = []
for a in t['arcs']:
    x = y = 0; r = []
    for dx, dy in a: x += dx; y += dy; r.append((x * sx + tx, y * sy + ty))
    arcs.append(r)
def anneau(ix):
    r = []
    for i in ix:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]; r += a if not r else a[1:]
    return r
TERRE = [Polygon(anneau(p[0]), [anneau(q) for q in p[1:]]).buffer(0) for g in t['objects']['land']['geometries'] for p in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']])]
polys = lambda g: [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon']
P = lambda g: ''.join('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in list(p.exterior.coords)[:-1]) + 'Z' for p in polys(g))
def fond(lon0, lon1, lat0, lat1, out, s=3):
    """Projection équirectangulaire simple. Une longitude > 180 traverse le Pacifique."""
    k = W / (lon1 - lon0); H = round((lat1 - lat0) * k); f = lambda L: [((x - lon0) * k, (lat1 - y) * k) for x, y in L]; vue = box(-6, -6, W + 6, H + 6); Q = []
    for g in TERRE:
        for p in polys(g):
            for d in ((0, 360) if lon1 > 180 else (0,)):
                r = [f([(x + d, y) for x, y in c.coords]) for c in (p.exterior, *p.interiors)]; q = Polygon(r[0], r[1:])
                if q.intersects(vue): Q.append(q.buffer(0).intersection(vue))
    cote = ''.join(P(q.simplify(.4)) for q in Q if q.area > 2)
    X, Y = np.meshgrid(np.arange(W * s) + .5, np.arange(H * s) + .5); lon = (lon0 + X / s / k + 180) % 360; lat = lat1 - Y / s / k
    v = lambda S, l: cv2.remap(S, (l / 360 * w - .5).astype(np.float32), ((90 - lat) / 180 * h - .5).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    im = np.where((lon < 180)[..., None], v(N[:, :w // 2], lon), v(N[:, w // 2:], lon - 180)); m = np.zeros((H * s, W * s), np.uint8)
    for q in Q:
        for p in polys(q):
            cv2.fillPoly(m, [(np.array(p.exterior.coords) * s).astype(np.int32)], 255)
            for r in p.interiors: cv2.fillPoly(m, [(np.array(r.coords) * s).astype(np.int32)], 0)   # la mer Caspienne
    m = cv2.GaussianBlur(m, (0, 0), .8)[..., None] / 255.; a = im.astype(np.float32); g = a.mean(2, keepdims=True)
    a = np.clip(((g + (a - g) * .62) - 128) * 1.18 + 140, 0, 255) * np.array([1., .985, .93])
    Image.fromarray(np.clip(a * m + np.array([214, 229, 238.]) * (1 - m), 0, 255).astype(np.uint8)).save(os.path.join(R, 'img/histoire', out), quality=80)
    return dict(vb=f'0 0 {W} {H}', land=cote), f
# ---- flèches (mêmes formes que cartes/tibet.py)
def fleche(p, l, t=3.4):
    q = LineString(p); n = q.length; c = q.interpolate(n - t * l * 1.6); e = q.interpolate(n); u = math.atan2(e.y - c.y, e.x - c.x)
    pt = Polygon([(e.x, e.y), (c.x + t * l * math.cos(u + math.pi / 2), c.y + t * l * math.sin(u + math.pi / 2)), (c.x + t * l * math.cos(u - math.pi / 2), c.y + t * l * math.sin(u - math.pi / 2))])
    return unary_union([substring(q, 0, n - t * l * 1.5).buffer(l, cap_style='flat', join_style='round', quad_segs=3), pt]).simplify(.08)
def arc(p, c):
    (x, y), (u, v) = p[0], p[-1]; m = ((x + u) / 2 + (v - y) * c, (y + v) / 2 - (u - x) * c)
    return [((1 - s) ** 2 * x + 2 * s * (1 - s) * m[0] + s * s * u, (1 - s) ** 2 * y + 2 * s * (1 - s) * m[1] + s * s * v) for s in [i / 14 for i in range(15)]]
court = lambda p, d0, d1: [LineString(p).interpolate(d0 + (LineString(p).length - d0 - d1) * i / 14).coords[0] for i in range(15)]
rond = lambda c, r: Point(c).buffer(r, quad_segs=6)
pt = lambda f, V: {k: [round(c, 1) for c in f([v])[0]] for k, v in V.items()}
# ---- fond « tibet-voisins »
B = (-1580000, -830000, 1490000, 870000); K = (B[2] - B[0]) / W
T = Transformer.from_crs(4326, '+proj=aea +lat_1=27 +lat_2=38 +lat_0=32 +lon_0=90', always_xy=True)
tv = lambda L: [((x - B[0]) / K, (B[3] - y) / K) for x, y in (T.transform(*q) for q in L)]
VV = dict(lhassa=(91.13, 29.65), chamdo=(97.17, 31.14), lithang=(100.27, 29.99), tawang=(91.86, 27.59), mustang=(83.96, 29.18), golog=(100.24, 34.47), gyirong=(85.38, 28.28), dharamshala=(76.32, 32.22), derge=(98.58, 31.81), batang=(99.1, 30.0), xining=(101.77, 36.62), chengdu=(104.06, 30.66))
F = lambda *k: tv([VV[x] for x in k]); V = pt(tv, VV)
etapes = [fleche(court(arc(F('batang', 'chamdo'), .15), 0, 2.5), 1.4), fleche(court(arc(F('chamdo', 'lhassa'), .1), 4, 5), 1.5), rond(V['lithang'], 11),
          fleche(court(arc(F('lithang', 'lhassa'), -.14), 5, 6), 1.5), rond(V['lhassa'], 8), fleche(court(arc(F('lhassa', 'tawang'), -.12), 3, 0), 1.3)]
# ---- « tibet-pays » : Lithang et le Golog sur la carte des deux Tibet (projection de cartes/tibet_pays.py)
TP = Transformer.from_crs(4326, '+proj=aea +lat_1=28 +lat_2=38 +lat_0=33 +lon_0=91', always_xy=True); kp = 2580000 / 720
tpf = lambda L: [((x + 1290000) / kp, (870000 - y) / kp) for x, y in (TP.transform(*q) for q in L)]
J = dict(pts=V, etapes=[P(x) for x in etapes], tp=pt(tpf, dict(lhassa=(91.13, 29.65), lithang=(100.27, 29.99), chamdo=(97.17, 31.14), golog=(100.24, 34.47), gyirong=(85.38, 28.28))))
# ---- le Colorado ; l’exil
c, f = fond(70, 268, 8, 62, 'tibet-colorado.webp'); c['pts'] = pt(f, dict(kham=(99.5, 30.5), mustang=(83.96, 29.18), hale=(253.67, 39.42), pekin=(116.4, 39.9), washington=(282.96, 38.9)))
c['fl'] = P(fleche(court(arc([c['pts']['kham'], c['pts']['hale']], .12), 5, 5), 1.3)); J['colorado'] = c
c, f = fond(-10, 108, 5, 60, 'tibet-exil.webp'); q = dict(lhassa=(91.13, 29.65), katmandou=(85.32, 27.72), dharamshala=(76.32, 32.22), tawang=(91.86, 27.59), paris=(2.35, 48.86), berne=(7.45, 46.95), delhi=(77.2, 28.6)); c['pts'] = pt(f, q)
A = lambda a, b, k, d0, d1, l: fleche(court(arc([c['pts'][a], c['pts'][b]], k), d0, d1), l)
c['fl'] = [P(unary_union([A('lhassa', 'tawang', -.3, 1, 0, 1), A('lhassa', 'katmandou', -.1, 3, 2, 1)])), P(A('dharamshala', 'berne', .14, 5, 6, 1.4))]; J['exil'] = c
json.dump(J, open(os.path.join(I, 'tibet2.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print({k: (v['vb'], len(v['land']), v['pts']) for k, v in J.items() if isinstance(v, dict) and 'land' in v}, J['pts'], J['tp'])
