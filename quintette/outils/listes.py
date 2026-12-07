"""Construit les listes de mots de Quintette et les écrit dans ../index.html.

Prérequis :  pip install wordfreq simplemma   et le paquet Debian « wfrench »
(/usr/share/dict/french). Lancer :  python listes.py
- mots acceptés : tous les mots de 5 lettres du dictionnaire (accents retirés) ;
- mots à deviner : formes de base (lemmes) assez fréquentes, sans anglicismes,
  noms propres, participes ni mots grossiers.
"""
import json, re, unicodedata, pathlib
import wordfreq, simplemma

DICO = '/usr/share/dict/french'
SEUIL = 2.45  # fréquence Zipf minimale d'un mot à deviner
EXCLUS = set('''boche négro garce conne connes pute putes chier merde salop salope pédés gouine nique
 niqué bitte diane alvin aubin marne corse havre liber mufti laird jerez douai xiang modus terri
 catin vagin'''.split())

zf = lambda w, l='fr': wordfreq.zipf_frequency(w, l)
lettres = re.compile(r'[a-zàâäçéèêëîïôöùûüÿœæ]+')

def sans_accents(w):
    w = w.replace('œ', 'oe').replace('æ', 'ae')
    return ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')

tous, exacts, valides = set(), set(), set()
for ligne in open(DICO, encoding='utf-8'):
    w = ligne.strip()
    if not w or w != w.lower() or not lettres.fullmatch(w):
        continue
    tous.add(w)
    s = sans_accents(w)
    if len(s) == 5 and s.isascii():
        exacts.add(w)
        valides.add(s.upper())

def garder(w):
    if w in EXCLUS or simplemma.lemmatize(w, lang='fr') != w:
        return False
    if zf(w, 'en') > zf(w) + 0.8:                                  # anglicisme
        return False
    if w.endswith('a') and w[:-1] + 'er' in tous:                  # passé simple : rocha
        return False
    if w.endswith('é') and w[:-1] + 'er' in tous:                  # participe : avalé
        return False
    if w.endswith('ée') and zf(w[:-1]) >= zf(w):                   # posée (garde armée, entrée)
        return False
    if w.endswith('ant') and any(w[:-3] + e in tous for e in ('er', 'ir', 're')):
        return False
    if w.endswith('u') and w[:-1] + 'ir' in tous:                  # couru
        return False
    return True

solutions, vus = [], set()
for w in wordfreq.top_n_list('fr', 300000):
    if zf(w) < SEUIL:
        break
    if w in exacts and sans_accents(w).upper() not in vus and garder(w):
        vus.add(sans_accents(w).upper())
        solutions.append(w)

ligne = ('/*MOTS*/const SOLUTIONS=' + json.dumps(' '.join(solutions), ensure_ascii=False)
         + ';const VALIDES=' + json.dumps(''.join(sorted(valides))) + ';/*FIN*/')
page = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
html = page.read_text(encoding='utf-8')
html = re.sub(r'/\*MOTS\*/.*?/\*FIN\*/', lambda m: ligne, html, flags=re.S)
page.write_text(html, encoding='utf-8')
print(f'{len(solutions)} mots à deviner, {len(valides)} mots acceptés')
