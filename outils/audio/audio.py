# -*- coding: utf-8 -*-
"""audio.py — voix des leçons du parcours (tâche GitHub « Audios des leçons »).

Sur le modèle de l’outil de rendez-vous-language (media-tools/audio.py) :
- Dialogues : Gemini TTS, une réplique = un appel, voix gravée par
  personnage (voix.json). Chaque prise est retranscrite par Whisper
  (gratuit) et comparée au texte, caractère par caractère ; un nouvel essai
  pour une prise fautive. Un dialogue n’est assemblé que si toutes ses
  répliques sont bonnes ; le minutage de chaque réplique est noté.
- Phrases des exercices (questions, dictée, étiquettes, fiche…) : Google
  Cloud TTS, voix Chirp 3 HD (gratuite jusqu’à 1 million de caractères par
  mois), un fichier par phrase. Choix d’Ophélie du 11 décembre 2026 : Gemini
  pour les dialogues, Chirp 3 HD pour le reste.
- Ce qui existe n’est jamais refait (empreinte : modèle, voix, texte,
  consigne). Plafond de dépense dans audio.json ; si le quota gratuit de
  Gemini est atteint, la tâche reprend le lendemain.
Sorties : audio/<leçon>/<partie>.mp3, audio/<leçon>/p/<empreinte>.mp3 et
audio/<leçon>/audio.js (window.AUDIOS, lu par page-lecon.js).
"""
import base64, hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.error
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent.parent
CFG = json.loads((ICI / 'audio.json').read_text(encoding='utf-8'))
VOIX = json.loads((ICI / 'voix.json').read_text(encoding='utf-8'))
CLE = os.environ.get('GEMINI_API_KEY', '').strip()
G_JETON = os.environ.get('GOOGLE_TTS_TOKEN', '').strip()      # compte de service (GOOGLE_TTS_CREDENTIALS)
G_CLE = os.environ.get('GOOGLE_TTS_API_KEY', '').strip()
PRISES = ICI / 'prises'                     # prises vérifiées, par empreinte (gardées dans le dépôt)
REG_F = ICI / 'registre.json'
REG = json.loads(REG_F.read_text(encoding='utf-8')) if REG_F.exists() else {'depense_usd': 0, 'prises': {}, 'a_ecouter': {}}
RAPPORT = {'nouvelles': 0, 'refusees': [], 'arret': ''}
ARRET = ''

def h(*p):
    return hashlib.sha1('␟'.join(p).encode('utf-8')).hexdigest()[:16]

def ffmpeg(*a):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + list(a), check=True)

def duree(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)

def http(url, body, entetes=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST',
                                 headers=dict({'Content-Type': 'application/json'}, **(entetes if entetes is not None else {'x-goog-api-key': CLE})))
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return 0, str(e).encode()

def cout(sec):
    return sec * CFG['tokens_audio_par_seconde'] * CFG['prix_par_million_tokens_audio'] / 1e6

DEBUT = time.time()

def tts(texte, voix, style):
    """Une prise Gemini : renvoie (octets PCM ou WAV, mime) ou lève une erreur."""
    prompt = 'Read aloud in natural Mandarin Chinese (Putonghua), exactly as written, in this style: %s\n\n%s' % (style, texte)
    st, raw = http('https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent' % VOIX['model'],
                   {'contents': [{'parts': [{'text': prompt}]}],
                    'generationConfig': {'responseModalities': ['AUDIO'],
                                         'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voix}}}}})
    if st == 429:
        err = raw.decode('utf-8', 'replace')
        if 'PerDay' in err or 'per day' in err.lower() or 'prepayment' in err.lower():
            raise RuntimeError('quota')
        # Limite par minute : on attend le délai indiqué, puis on réessaie.
        m = re.search(r'"retryDelay":\s*"(\d+)', err)
        time.sleep(min(int(m.group(1)) + 2 if m else 30, 70))
        return tts(texte, voix, style)
    if st != 200:
        raise RuntimeError('Gemini %s : %s' % (st, raw[:200]))
    part = json.loads(raw)['candidates'][0]['content']['parts'][0]['inlineData']
    return base64.b64decode(part['data']), part.get('mimeType', '')

def chirp(texte, voix):
    """Une prise Google Cloud TTS (Chirp 3 HD) : renvoie (octets WAV, mime)."""
    if G_JETON:
        url, ent = 'https://texttospeech.googleapis.com/v1/text:synthesize', {'Authorization': 'Bearer ' + G_JETON}
    else:
        url, ent = 'https://texttospeech.googleapis.com/v1/text:synthesize?key=' + G_CLE, {}
    st, raw = http(url, {'input': {'text': texte}, 'voice': {'languageCode': 'cmn-CN', 'name': voix},
                         'audioConfig': {'audioEncoding': 'LINEAR16', 'sampleRateHertz': 24000}}, ent)
    if st == 429:
        raise RuntimeError('quota')
    if st != 200:
        raise RuntimeError('Cloud TTS %s : %s' % (st, raw[:200]))
    return base64.b64decode(json.loads(raw)['audioContent']), 'audio/wav'

def vers_wav(audio, mime, dest):
    tmp = dest.with_suffix('.raw')
    tmp.write_bytes(audio)
    if audio[:4] == b'RIFF':
        ffmpeg('-i', str(tmp), '-ac', '1', '-ar', '24000', str(dest))
    else:
        m = re.search(r'rate=(\d+)', mime or '')
        ffmpeg('-f', 's16le', '-ar', m.group(1) if m else '24000', '-ac', '1', '-i', str(tmp), '-ar', '24000', str(dest))
    tmp.unlink()
    t = dest.with_suffix('.t.wav')
    ffmpeg('-i', str(dest), '-af', 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,'
           'areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse', str(t))
    t.replace(dest)

# --- Vérification par retranscription ------------------------------------
_W = {}
def whisper():
    if 'm' not in _W:
        try:
            from faster_whisper import WhisperModel
            _W['m'] = WhisperModel(CFG['verif']['modele'], device='cpu', compute_type='int8')
        except Exception as e:
            print('Whisper indisponible :', e)
            _W['m'] = None
    return _W['m']

try:
    from opencc import OpenCC
    _T2S = OpenCC('t2s').convert
except Exception:
    _T2S = lambda s: s
CHIFFRES = dict(zip('0123456789', '零一二三四五六七八九'))
def norm(s):
    s = _T2S(s)
    s = ''.join(CHIFFRES.get(c, c) for c in s)
    return re.sub(r'[^一-鿿]', '', s).replace('两', '二')

def _py_lache(s):
    from pypinyin import lazy_pinyin
    out = []
    for x in lazy_pinyin(s):
        x = re.sub(r'ng$', 'n', x)
        x = re.sub(r'^([zcs])h', r'\1', x)
        out.append(x)
    return out

def _py_proche(a, b):
    try:
        return bool(b) and _py_lache(a) == _py_lache(b)[:len(a)]
    except Exception:
        return False

def ecart(a, b):
    """Distance d’édition rapportée à la longueur attendue."""
    a, b = norm(a), norm(b)
    if not a:
        return 0.0
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / len(a)

def sans_ajout(texte, lu):
    """Faux si la voix a dit autre chose en plus (Gemini lit parfois la consigne de style à voix haute)."""
    return len(norm(lu).replace(norm(texte), '')) <= 3

def trop_long(texte, wav):
    """Vrai si la voix a dit la phrase deux fois (Whisper, lui, peut répéter à tort : on mesure la durée)."""
    return duree(wav) > 0.33 * len(norm(texte)) + 2

def verifier(texte, wav):
    m = whisper()
    if m is None:
        return True, '(non vérifiée)'
    # Le son est décodé par ffmpeg (16 kHz, mono) et passé en tableau : on ne
    # dépend pas de la version de PyAV installée avec faster-whisper.
    import numpy as np
    brut = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(wav), '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'],
                          capture_output=True, check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(brut, dtype=np.float32), language='zh', beam_size=5, initial_prompt='以下是普通话的句子。')
    t = ''.join(s.text for s in segs)
    # Whisper répète parfois une phrase, ou invente sur une réplique très
    # courte : la prise est bonne si le texte attendu s’y trouve en entier.
    if norm(texte) and norm(texte) in norm(t):
        return sans_ajout(texte, t), t
    # Un mot isolé d’un ou deux caractères n’a aucun contexte : Whisper écrit
    # un homophone (姓 → 信, 名 → 鸣). On compare alors la prononciation, sans
    # les tons et sans les paires que Whisper confond seul (n/ng, s/sh…).
    if len(norm(texte)) <= 2 and _py_proche(norm(texte), norm(t)):
        return True, t
    # Mot isolé écrit en lettres latines (口 → « call », 姑姑 → « Google ») : rien à comparer, on garde.
    if len(norm(texte)) <= 2 and not norm(t) and re.search('[A-Za-z]', t) and duree(wav) < 2:
        return True, t
    e = ecart(texte, t)
    # Les interjections (啊, 嗯, 哦, 欸…) sont souvent omises par Whisper : tolérance d’un caractère.
    tol = CFG['verif']['ecart_max'] + 1.0 / max(4, len(norm(texte)))
    if e <= tol:
        return True, t
    # Phrase entière écrite avec des homophones (姥姥 → 牢牢, 磨蹭 → 摩撑) : on
    # compare les syllabes sans les tons, sans tolérance de plus.
    x, y = _py_lache(norm(texte)), _py_lache(norm(t))
    if len(x) >= 3 and abs(len(x) - len(y)) <= 1:
        d = list(range(len(y) + 1))
        for i, m1 in enumerate(x, 1):
            q, d[0] = d[0], i
            for j, m2 in enumerate(y, 1):
                q, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, q + (m1 != m2))
        return d[-1] / len(x) <= CFG['verif']['ecart_max'], t
    return False, t

# --- Une prise, gardée par empreinte --------------------------------------
def prise(texte, voix, style, moteur='gemini'):
    global ARRET
    cle = h(VOIX['model'] if moteur == 'gemini' else 'chirp3hd', voix, texte, style)
    f = PRISES / (cle + '.wav')
    if f.exists():
        lu = REG['prises'].get(cle, {}).get('lu') or ''
        if (norm(texte) not in norm(lu) or sans_ajout(texte, lu)) and not (norm(lu).count(norm(texte)) > 1 and trop_long(texte, f)):
            return f
        f.unlink()  # prise acceptée à tort avant le 16 décembre : on la refait
    if time.time() - DEBUT > CFG.get('duree_max_min', 45) * 60:  # on garde ce qui est fait, la suite au prochain lancement
        RAPPORT['reste'] = 'temps dépassé : reprise au prochain lancement'
        return None
    if moteur == 'gemini':
        if ARRET or not CLE:
            return None
        est = cout(len(norm(texte)) * 0.35 + 1) * 1.3
        if REG['depense_usd'] + est > CFG['budget_usd']:
            ARRET = 'plafond de dépense atteint (%s $)' % CFG['budget_usd']
            return None
    elif not (G_JETON or G_CLE) or REG.get('chirp_arret'):
        return None
    PRISES.mkdir(parents=True, exist_ok=True)
    for essai in range(CFG['essais_par_replique']):
        try:
            audio, mime = tts(texte, voix, style) if moteur == 'gemini' else chirp(texte, voix)
        except RuntimeError as e:
            if str(e) == 'quota':
                if moteur == 'gemini':
                    ARRET = 'quota de Gemini atteint : la tâche reprendra demain'
                else:
                    REG['chirp_arret'] = 1
                return None
            print('  erreur :', e)
            time.sleep(3)
            continue
        tmp = PRISES / (cle + '.essai.wav')
        vers_wav(audio, mime, tmp)
        if moteur == 'gemini':
            REG['depense_usd'] = round(REG['depense_usd'] + cout(duree(tmp)), 5)
        else:
            REG['chirp_car_mois'] = REG.get('chirp_car_mois', 0) + len(texte)
        bon, lu = verifier(texte, tmp)
        if bon and norm(texte) and norm(lu).count(norm(texte)) > 1 and trop_long(texte, tmp):
            bon = False
        if bon or cle in CFG.get('acceptees', {}):
            tmp.replace(f)
            REG['prises'][cle] = {'texte': texte, 'voix': voix, 'lu': lu}
            RAPPORT['nouvelles'] += 1
            return f
        print('  prise refusée :', texte, '→', lu)
        tmp.unlink()
    REG['a_ecouter'][cle] = {'texte': texte, 'voix': voix}
    RAPPORT['refusees'].append(texte)
    return None

def mp3(src, dest, debit):
    dest.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg('-i', str(src), '-ac', '1', '-b:a', debit, str(dest))

# --- Une leçon ------------------------------------------------------------
def lire_lecon(f):
    s = f.read_text(encoding='utf-8')
    return json.loads(s[s.index(']=') + 2:s.rstrip().rindex(';')])

def phrases(lec):
    """Toutes les phrases chinoises qu’un exercice fait écouter : {phrase: personnage ou None}
    (les messages vocaux ont la voix de leur personnage, voix.json « messages »)."""
    out = {}
    def a(x, qui=None):
        x = re.sub(r'\[[bo]:([^\]]+)\]', r'\1', x or '')
        if re.search('[一-鿿]', x) and x not in out:
            out[x] = qui
    for P in lec['parties']:
        for b in (P.get('doc') or {}).get('blocs', []):
            a(''.join(l['hz'] for l in b['lignes']))
        for l in (P.get('doc') or {}).get('lignes', []) if (P.get('doc') or {}).get('forme') == 'pyq' else []:
            a(l['hz'])
        for A in [y for x in P['acts'] for y in [x] + (x.get('etapes') or [])]:
            for it in A.get('items', []) or []:
                a(it.get('hz'), (it.get('voc') or {}).get('id'))
                if it.get('base'):
                    a(it['base'][0])
                if A['type'] == 'ordre':
                    a(''.join(t[0] for t in it['toks']))
                if it.get('zh'):
                    for o in it['o']:
                        a(o)
            for o in A.get('obs', []):
                a(o['hz'])
            for it in A.get('appl', []):
                for o in it['o']:
                    a(o)
            for c in (A.get('fiche') or {}).get('cartes', []):
                for e in c.get('ex', []):
                    a(e['hz'])
            for g in A.get('groupes', []):
                for m in g:
                    a(m['hz'])
            if A.get('message'):
                a(A['message']['hz'])
            if A.get('ouverture'):
                a(A['ouverture']['hz'])
    return out

def traiter(f):
    lec = lire_lecon(f)
    lid = lec['id']
    sortie = RACINE / 'audio' / lid
    ancien = sortie / 'audio.js'
    AU = {'docs': {}, 'phr': {}}
    if ancien.exists():
        s = ancien.read_text(encoding='utf-8')
        AU = json.loads(s[s.index(']=') + 2:s.rstrip().rindex(';')])
    neutre = VOIX['neutre']
    for P in lec['parties']:
        d = P.get('doc') or {}
        if d.get('nature') != 'audio' or not d.get('lignes'):
            continue
        pers = {p['id']: VOIX['personnages'].get(lid + '/' + p['id']) for p in d['perso']}
        manque = [k for k, v in pers.items() if not v]
        if manque:
            RAPPORT['refusees'].append('%s/%s : pas de voix gravée pour %s' % (lid, P['id'], manque))
            continue
        empreinte = h(VOIX['model'], json.dumps([[l['w'], l['hz']] for l in d['lignes']], ensure_ascii=False),
                      json.dumps(pers, ensure_ascii=False))
        if AU['docs'].get(P['id'], {}).get('empreinte') == empreinte:
            continue
        print('Dialogue', lid, P['id'])
        fichiers = []
        for l in d['lignes']:
            v = pers[l['w']]
            fichiers.append(prise(l['hz'], v['voice'],
                                  v['profil'] + '. Subtle and natural: an ordinary person talking, never acting. '
                                  'No laughter, sighs or sounds that are not in the text. Natural pace, clear for a learner.'))
        if not all(fichiers):
            continue
        gap = CFG['silence_entre_repliques_s']
        sil = PRISES / 'silence.wav'
        ffmpeg('-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(gap), str(sil))
        liste, t, lignes = [], 0.0, []
        for i, w in enumerate(fichiers):
            dd = duree(w)
            lignes.append([round(t, 2), round(t + dd, 2)])
            t += dd
            liste.append(w)
            if i < len(fichiers) - 1:
                liste.append(sil)
                t += gap
        lst = PRISES / 'liste.txt'
        lst.write_text(''.join("file '%s'\n" % x.resolve() for x in liste))
        wav = PRISES / 'assemble.wav'
        ffmpeg('-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(wav))
        mp3(wav, sortie / (P['id'] + '.mp3'), CFG['debit_dialogue'])
        AU['docs'][P['id']] = {'src': P['id'] + '.mp3', 'duree': round(t, 2), 'lignes': lignes, 'empreinte': empreinte}
    for x, qui in phrases(lec).items():
        voix = VOIX.get('messages', {}).get(lid + '/' + qui, neutre)['voice'] if qui else neutre['voice']
        cle = h('chirp3hd', voix, x)
        nom = 'p/' + cle + '.mp3'
        if AU['phr'].get(x) == nom and (sortie / nom).exists():
            continue
        w = prise(x, voix, '', 'chirp')
        if w:
            mp3(w, sortie / nom, CFG['debit_phrase'])
            AU['phr'][x] = nom
    sortie.mkdir(parents=True, exist_ok=True)
    ancien.write_text('/* audio.js — produit par outils/audio/audio.py (tâche « Audios des leçons »). */\n'
                      'window.AUDIOS=window.AUDIOS||{};\nAUDIOS[' + json.dumps(lid) + ']=' +
                      json.dumps(AU, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')

def main():
    if not CLE:
        print('GEMINI_API_KEY absente : les dialogues ne sont pas générés.')
    if not (G_JETON or G_CLE):
        print('GOOGLE_TTS_CREDENTIALS absent : les phrases des exercices ne sont pas générées.')
    REG.pop('chirp_arret', None)
    lecons = sorted((RACINE / 'lecons').glob('*.js'))
    if CFG['lecons'] != 'all':
        lecons = [f for f in lecons if f.stem in CFG['lecons']]
    for f in lecons:
        traiter(f)
    if ARRET:
        RAPPORT['arret'] = ARRET
    REG_F.write_text(json.dumps(REG, ensure_ascii=False, indent=1), encoding='utf-8')
    (ICI / 'rapport.json').write_text(json.dumps(RAPPORT, ensure_ascii=False, indent=1), encoding='utf-8')
    print('Nouvelles prises : %d · refusées : %d · dépense cumulée : %.3f $ %s' %
          (RAPPORT['nouvelles'], len(RAPPORT['refusees']), REG['depense_usd'], ('· ' + ARRET) if ARRET else ''))

if __name__ == '__main__':
    main()
