# Help in another language: the English help page (new6.html) with every piece of text swapped for its translation
# (translation memory i18n_help/tm/<lang>.json) and every screenshot swapped for the same screen in that language (shots_<lang>/).
import re, json, os, base64, hashlib, copy
from bs4 import BeautifulSoup
from seg import segments, key, ATTRS
H = '/home/claude/help'
EXT = open('/home/claude/repo/BonAutoFillPage/i18n.js').read()
def _obj(name): return dict(re.findall(r"(\w+): '([^']+)'", re.search(r'(?:export )?const ' + name + r' = \{(.*?)\};', EXT, re.S).group(1)))
LANGS, EN = _obj('LANGS'), _obj('EN')
BETA = set(re.findall(r"'(\w+)'", re.search(r'BETA = new Set\(\[(.*?)\]\)', EXT).group(1)))
RTL = set(re.findall(r"'(\w+)'", re.search(r'RTL = new Set\(\[(.*?)\]\)', EXT).group(1)))
def lang_name(k): return LANGS[k] + (f' ({EN[k]})' if k in EN else '') + (' · beta' if k in BETA else '')  # same as the extension's langName()
def tm_load(lang):
    p = f'{H}/i18n_help/tm/{lang}.json'
    return json.load(open(p)) if os.path.exists(p) else {'segments': {}, 'attrs': {}, 'ui': {}}
IMG = re.compile(r'<img [^>]*?/?>')
def norm(k): return re.sub(r'src="data:image/[^"]+"', 'src="IMG"', k)

# English screenshot file (by its bytes) → that screenshot in the other language
def shot_map(lang):
    m = {}
    for f in os.listdir(f'{H}/shots2'):
        if f.endswith('.png') and os.path.exists(f'{H}/shots_{lang}/{f}'):
            m[hashlib.md5(open(f'{H}/shots2/{f}', 'rb').read()).hexdigest()] = f'{H}/shots_{lang}/{f}'
    return m

def localize(S, lang):
    tm = tm_load(lang); miss = {'segments': [], 'attrs': []}
    S2 = re.sub(r'<template id="removed-versions">.*?</template>', '<template id="removed-versions"></template>', S, flags=re.S)
    soup = BeautifulSoup(S2, 'html.parser')
    for el in segments(soup):
        k = norm(key(el)); t = tm['segments'].get(k)
        if t is None: miss['segments'].append(k); continue
        imgs = IMG.findall(key(el)); it = iter(imgs)
        t = re.sub(r'<img [^>]*?src="IMG"[^>]*?/?>', lambda m: next(it, m.group(0)), t)
        el.clear(); el.append(BeautifulSoup(t, 'html.parser'))
    for el in soup.find_all(attrs={'data-seg': True}): el.unwrap()
    # pictures keep their English file names in every language
    for im in soup.find_all('img'):
        if im.get('alt'): im['data-n'] = (re.sub(r'[^a-z0-9]+', '-', im['alt'].lower()).strip('-')[:48] or 'image')
    for a in ATTRS:
        for el in soup.body.find_all(attrs={a: True}):
            v = el[a]
            if v.startswith('data:') or not re.search(r'[A-Za-z]{2}', v): continue
            if v in tm['attrs']: el[a] = tm['attrs'][v]
            else: miss['attrs'].append(v)
    soup.html['lang'] = lang; soup.html['dir'] = 'rtl' if lang in RTL else 'ltr'
    out = str(soup)
    # screenshots in this language
    sm = shot_map(lang)
    def swap(m):
        raw = base64.b64decode(m.group(2)); f = sm.get(hashlib.md5(raw).hexdigest())
        return m.group(0) if not f else f'src="data:image/{m.group(1)};base64,' + base64.b64encode(open(f, 'rb').read()).decode() + '"'
    out = re.sub(r'src="data:image/(png);base64,([A-Za-z0-9+/=]+)"', swap, out)
    miss['segments'] = list(dict.fromkeys(miss['segments'])); miss['attrs'] = sorted(set(miss['attrs']))
    return out, miss, tm.get('ui', {})
