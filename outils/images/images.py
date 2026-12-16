# -*- coding: utf-8 -*-
"""Images des leçons : génération gratuite (Cloudflare Workers AI) et vérification.

Règle d’Ophélie (11 décembre 2026) : quand une leçon codée a besoin d’images
(portraits, scènes), elles se génèrent toutes seules, gratuitement. Jamais
de dessin SVG fait à la main.

Chaque leçon déclare dans son script (outils/lecons/<id>.py) une liste
'images' :
  {'id': 'marie', 'desc': 'Marie : grande, mince, cheveux longs blonds…',
   'prompt': 'Portrait photo of …' (anglais),
   'verif': [{'qen': 'Is the person wearing glasses?', 'oui': True}, …],
   'seed': 1 (facultatif : le changer force une nouvelle génération)}

Ce script (lancé par .github/workflows/images-lecons.yml) :
  1. lit toutes les leçons (lecons/*.js) ;
  2. pour chaque image absente ou dont la description a changé, génère
     avec Flux Schnell (@cf/black-forest-labs/flux-1-schnell) ;
  3. vérifie chaque trait demandé avec un modèle de vision
     (@cf/meta/llama-3.2-11b-vision-instruct) : jusqu’à 3 essais, graine
     changée à chaque fois ; une image qui ne passe pas est gardée mais
     marquée « à revoir » dans le rapport ;
  4. écrit img/lecons/<id>/<image>.webp et img/lecons/<id>/images.js
     (window.IMAGES), plus outils/images/rapport.json.
Quota gratuit : 10 000 neurones par jour. Quand il est épuisé, le script
s’arrête proprement ; la tâche reprend le lendemain matin.

Usage : CLOUDFLARE_ACCOUNT_ID=… CLOUDFLARE_API_TOKEN=… python3 outils/images/images.py [--essai]
"""
import base64, hashlib, io, json, os, re, subprocess, sys, time, urllib.request, urllib.error

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ACC = os.environ.get('CLOUDFLARE_ACCOUNT_ID', '').strip()
TOK = os.environ.get('CLOUDFLARE_API_TOKEN', '').strip()
FLUX = '@cf/black-forest-labs/flux-1-schnell'
VISION = '@cf/meta/llama-3.2-11b-vision-instruct'
ESSAIS = 3
PAS = 6           # étapes de diffusion (8 au plus)
TAILLE = 768      # côté de l’image publiée, en pixels
RAPPORT = os.path.join(RACINE, 'outils', 'images', 'rapport.json')


class Quota(Exception):
    pass


def appel(modele, corps):
    u = 'https://api.cloudflare.com/client/v4/accounts/%s/ai/run/%s' % (ACC, modele)
    req = urllib.request.Request(u, data=json.dumps(corps).encode(), method='POST',
                                 headers={'Authorization': 'Bearer ' + TOK, 'Content-Type': 'application/json'})
    for essai in range(3):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read().decode())['result']
        except urllib.error.HTTPError as e:
            txt = e.read().decode(errors='replace')
            if e.code == 429 or 'neurons' in txt.lower() or '3036' in txt:
                raise Quota(txt[:300])
            if e.code >= 500 and essai < 2:
                time.sleep(5); continue
            raise RuntimeError('%s %s : %s' % (modele, e.code, txt[:300]))
        except urllib.error.URLError:
            if essai < 2: time.sleep(5); continue
            raise


def generer(prompt, seed):
    r = appel(FLUX, {'prompt': prompt, 'steps': PAS})  # Flux n’accepte pas de graine : chaque essai diffère
    return base64.b64decode(r['image'])


_ACCORD = False
def verifier(img, verif):
    """Liste des traits qui ne correspondent pas (vide : tout est bon)."""
    global _ACCORD
    if not verif:
        return []
    if not _ACCORD:
        try: appel(VISION, {'prompt': 'agree'})
        except Quota: raise
        except Exception: pass
        _ACCORD = True
    octets = list(img)
    rates = []
    for v in verif:
        q = v['qen'] + ' Answer with one word: yes or no.'
        r = appel(VISION, {'messages': [{'role': 'user', 'content': q}], 'image': octets, 'max_tokens': 5})
        rep = (r.get('response') or '').strip().lower()
        oui = rep.startswith('yes')
        if oui != bool(v['oui']):
            rates.append('%s → %s' % (v['qen'], rep or '?'))
    return rates


def webp(img):
    from PIL import Image
    im = Image.open(io.BytesIO(img)).convert('RGB')
    im.thumbnail((TAILLE, TAILLE))
    out = io.BytesIO(); im.save(out, 'WEBP', quality=82)
    return out.getvalue(), im.size


def lecons():
    js = ("global.window=global;const fs=require('fs');const d=%r;for(const f of fs.readdirSync(d))"
          "if(f.endsWith('.js'))require(d+'/'+f);console.log(JSON.stringify(window.LECONS||{}))" % os.path.join(RACINE, 'lecons'))
    return json.loads(subprocess.check_output(['node', '-e', js]))


def empreinte(im):
    return hashlib.sha1(json.dumps([im['prompt'], im.get('seed', 0), im.get('verif', [])], sort_keys=True).encode()).hexdigest()[:12]


def charge_manifeste(lid):
    p = os.path.join(RACINE, 'img', 'lecons', lid, 'images.js')
    if not os.path.exists(p): return {}
    t = open(p, encoding='utf8').read()
    m = re.search(r'=\s*(\{.*\});\s*$', t, re.S)
    return json.loads(m.group(1)) if m else {}


def ecrit_manifeste(lid, man):
    d = os.path.join(RACINE, 'img', 'lecons', lid); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'images.js'), 'w', encoding='utf8').write(
        '/* Produit par outils/images/images.py, ne pas modifier à la main. */\n'
        'window.IMAGES=window.IMAGES||{};\nIMAGES[%s]=%s;\n' % (json.dumps(lid), json.dumps(man, ensure_ascii=False, sort_keys=True)))


def faire(im, lid, rapport):
    seed = int(im.get('seed', 1))
    meilleur = None
    for k in range(ESSAIS):
        img = generer(im['prompt'], seed + 1000 * k)
        rates = verifier(img, im.get('verif', []))
        print('  %s/%s essai %d : %s' % (lid, im['id'], k + 1, 'bon' if not rates else '; '.join(rates)))
        if meilleur is None or len(rates) < len(meilleur[1]):
            meilleur = (img, rates, seed + 1000 * k)
        if not rates: break
    img, rates, s = meilleur
    rapport.setdefault(lid, {})[im['id']] = {'statut': 'bon' if not rates else 'à revoir', 'traits_rates': rates,
                                             'graine': s, 'date': time.strftime('%Y-%m-%d')}
    return img


def main():
    if not ACC or not TOK:
        print('Secrets CLOUDFLARE_ACCOUNT_ID et CLOUDFLARE_API_TOKEN absents : rien à faire.'); return 0
    if '--essai' in sys.argv:
        im = {'id': 'essai', 'prompt': 'Portrait photo of a smiling young French woman with long blond hair, blue eyes and glasses, plain light background, natural light', 'seed': 3,
              'verif': [{'qen': 'Is the person wearing glasses?', 'oui': True}, {'qen': 'Does the person have short hair?', 'oui': False}]}
        rap = {}
        img = faire(im, 'essai', rap)
        w, taille = webp(img)
        os.makedirs('/tmp/essai-images', exist_ok=True)
        open('/tmp/essai-images/essai.webp', 'wb').write(w)
        print(json.dumps(rap, ensure_ascii=False, indent=1)); return 0
    rapport = json.load(open(RAPPORT, encoding='utf8')) if os.path.exists(RAPPORT) else {}
    faits = 0
    try:
        for lid, L in lecons().items():
            ims = L.get('images') or []
            if not ims: continue
            man = charge_manifeste(lid)
            for im in ims:
                h = empreinte(im)
                f = os.path.join(RACINE, 'img', 'lecons', lid, im['id'] + '.webp')
                if man.get(im['id'], {}).get('h') == h and os.path.exists(f): continue
                try:
                    img = faire(im, lid, rapport)
                except RuntimeError as e:  # prompt refusé à tort : on garde l’image d’avant, on continue
                    print('  %s/%s refusé : %s' % (lid, im['id'], e))
                    rapport.setdefault(lid, {})[im['id']] = {'statut': 'refusé', 'traits_rates': [str(e)[:200]], 'date': time.strftime('%Y-%m-%d')}
                    continue
                w, (lx, ly) = webp(img)
                os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(w)
                man[im['id']] = {'src': 'img/lecons/%s/%s.webp' % (lid, im['id']), 'h': h, 'w': lx, 'ht': ly,
                                 'revoir': rapport[lid][im['id']]['statut'] != 'bon'}
                ecrit_manifeste(lid, man); faits += 1
            for k in list(man):
                if k not in {i['id'] for i in ims}: del man[k]
            ecrit_manifeste(lid, man)
    except Quota as q:
        print('Quota gratuit du jour atteint : reprise demain matin. (%s)' % q)
    json.dump(rapport, open(RAPPORT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('%d image(s) générée(s).' % faits)
    return 0


if __name__ == '__main__':
    sys.exit(main())
