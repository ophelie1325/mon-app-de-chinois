# -*- coding: utf-8 -*-
"""Images libres pour les modules : chercher, télécharger, regarder.
  python3 outils/histoire/images.py cherche "Banpo"            Wikimedia Commons : titre, licence, auteur, description
  python3 outils/histoire/images.py cleveland "tang horse"     Musée de Cleveland, œuvres CC0
  python3 outils/histoire/images.py met 72376                  fiche du Met (numéro d’objet) : image si domaine public
  python3 outils/histoire/images.py prend "Banpo bowl.jpg" f.jpg [largeur]   télécharge depuis Commons
  python3 outils/histoire/images.py planche sortie.png f1.jpg f2.jpg…        planche à REGARDER avant de choisir
Commons répond souvent 429 : c’est une limite partagée. On attend et on recommence, on ne conclut pas « rien trouvé »."""
import json, re, subprocess, sys, time, urllib.parse
UA = 'CoachChinois/1.0 (https://chinese.peiban.fr; projet pedagogique)'
def curl(u, sortie=None):
    for k in range(60):
        r = subprocess.run(['curl', '-s', '-L', '-m', '60', '-A', UA, '-o', sortie or '/tmp/_images', '-w', '%{http_code}', u], capture_output=True, text=True).stdout
        if r == '200': return sortie or open('/tmp/_images', encoding='utf-8').read()
        if r == '404': break
        time.sleep(4)   # Commons annonce « retry-after: 1 »
    sys.exit(f'{r} {u}')
net = lambda t: re.sub('<[^>]+>', '', t or '').strip().replace('\n', ' ')
def cherche(q):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', format='json', generator='search', gsrnamespace=6, gsrlimit=50, gsrsearch=q + ' filetype:bitmap', prop='imageinfo', iiprop='extmetadata|size', iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist|ImageDescription'))
    for p in json.loads(curl(u)).get('query', {}).get('pages', {}).values():
        i = p['imageinfo'][0]; e = {k: net(v.get('value')) for k, v in i['extmetadata'].items()}
        print(p['title'][5:], '|', e.get('LicenseShortName'), '|', e.get('Artist', '')[:40], '|', i['width'], i['height'], '|', e.get('ImageDescription', '')[:260])
def cleveland(q):
    u = 'https://openaccess-api.clevelandart.org/api/artworks/?' + urllib.parse.urlencode(dict(q=q, cc0=1, has_image=1, limit=20))
    for d in json.loads(curl(u))['data']: print(d['accession_number'], '|', d['title'], '|', d['creation_date'], '|', (d['culture'] or [''])[0], '|', d['measurements'], '|', d['url'], '|', d['images']['web']['url'])
def met(n):
    d = json.loads(curl('https://collectionapi.metmuseum.org/public/collection/v1/objects/' + n)); print({k: d[k] for k in ('title', 'period', 'dynasty', 'objectDate', 'dimensions', 'isPublicDomain', 'primaryImageSmall', 'objectURL')})
def prend(t, f, w='1100'): curl(f'https://commons.wikimedia.org/wiki/Special:FilePath/{urllib.parse.quote(t)}?width={w}', f); print(f)
def planche(out, *F):
    from PIL import Image, ImageDraw
    o = Image.new('RGB', (440 * 4, 355 * ((len(F) + 3) // 4)), 'white')
    for k, f in enumerate(F):
        i = Image.open(f).convert('RGB'); i.thumbnail((436, 330)); x, y = 440 * (k % 4), 355 * (k // 4); o.paste(i, (x, y + 22)); ImageDraw.Draw(o).text((x + 4, y + 4), f[-70:], fill='red')
    o.save(out)
if __name__ == '__main__': globals()[sys.argv[1]](*sys.argv[2:])
