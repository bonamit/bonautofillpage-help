# Help site v1.0.1 from the approved help artifact (new6.html): the same page, with styles, script and pictures as files.
#   index.html            → picks the visitor's language (English for now) and opens en/
#   en/index.html         → the help (identical to the artifact)
#   en/print.html         → every topic open, for Ctrl+P → Save as PDF → BonAutoFillPage-Help-en.pdf
#   en/privacy.html       → the privacy policy as its own page (the address for the Chrome Web Store)
#   en/<old page>.html    → the v1.8–v1.9 page addresses still work (the extension links to en/manager.html)
import re, base64, hashlib, os, shutil, html, zipfile
SRC = '/home/claude/help/new6.html'; OUT = '/home/claude/help/site/bonautofillpage-help'; VER = 'v1.0.1'
import sys, json
sys.path.insert(0, '/home/claude/help')
from localize import localize, lang_name, tm_load
shutil.rmtree(OUT, ignore_errors=True); [os.makedirs(f'{OUT}/{d}', exist_ok=True) for d in ('assets', 'tools')]
S_EN = open(SRC).read()
# languages with a finished help translation (every piece translated); English first
DONE = ['en'] + [l for l in sys.argv[1:]]
MISSING = {}
# words the script and the builder show, per language (English = the key)
def UI(lang, s): return tm_load(lang).get('ui', {}).get(s, s) if lang != 'en' else s

from localize import RTL
def page_words(lang):
  # the words help.js shows, in this language (English needs none)
  if lang == 'en': return ''
  ui = tm_load(lang).get('ui', {})
  return '\n<script>window.HL=' + json.dumps(ui, ensure_ascii=False) + ';</script>\n<style>:root{--opened:' + json.dumps('  ' + ui.get('✓ opened', '✓ opened'), ensure_ascii=False) + '}</style>'
def lang_select(lang, sel):
  # the same names as the extension's ⚙ → Language: “हिन्दी (Hindi)”, “Português (Portuguese) · beta”
  aria = re.search(r'aria-label="([^"]*)"', sel).group(1)
  opts = ''.join(f'<option value="{l}"{" selected" if l == lang else ""}>{html.escape(lang_name(l))}</option>' for l in DONE)
  return f'<select id="lang" aria-label="{aria}"{" disabled" if len(DONE) < 2 else ""}>{opts}</select>'
def js_i18n(js):
  # every word the script shows goes through T(): the page's own words (window.HL) or English
  js = 'var HL=window.HL||{}; function T(s){ return HL[s]||s; }\n' + js
  R = [("title=\"Back to the search results\">← Back to results ('", "title=\"'+T('Back to the search results')+'\">← '+T('Back to results')+' ('"),
       ("</b> match'+(marks.length===1?'':'es')+' for “'", "</b>'+(marks.length===1?T(' match'):T(' matches'))+T(' for “')"),
       ('title="Previous match" aria-label="Previous match"', 'title="\'+T(\'Previous match\')+\'" aria-label="\'+T(\'Previous match\')+\'"'),
       ('title="Next match" aria-label="Next match"', 'title="\'+T(\'Next match\')+\'" aria-label="\'+T(\'Next match\')+\'"'),
       ('title="Clear the highlights (Esc)" aria-label="Clear the highlights"', 'title="\'+T(\'Clear the highlights (Esc)\')+\'" aria-label="\'+T(\'Clear the highlights\')+\'"'),
       ("' result'+(hits.length===1?'':'s')", "(hits.length===1?T(' result'):T(' results'))"),
       ("b.textContent='🔗 Link'", "b.textContent=T('🔗 Link')"),
       ("b.title='Copy a link to this topic'", "b.title=T('Copy a link to this topic')"),
       ("'Copy a link to the topic “'", "T('Copy a link to the topic “')"),
       ("toast('Link copied')", "toast(T('Link copied'))"),
       ("prompt('Copy this link:', u)", "prompt(T('Copy this link:'), u)")]
  for a, b in R:
    assert a in js, a; js = js.replace(a, b)
  # the language list: open the same page and topic in the chosen language, and remember the choice
  js += """
(function(){ var sel=document.getElementById('lang'); if(!sel) return;
  sel.addEventListener('change', function(){ var l=sel.value; try{ localStorage.setItem('bon-help-lang', l); }catch(x){}
    var page=(location.pathname.split('/').pop()||'index.html'); location.href='../'+l+'/'+page+location.hash; }); })();
"""
  return js

def build(lang):
  global S
  if lang == 'en': S = S_EN
  else:
    S, miss, _ = localize(S_EN, lang)
    if miss['segments'] or miss['attrs']: MISSING[lang] = miss
  os.makedirs(f'{OUT}/{lang}/img', exist_ok=True)

  # pictures → files (named from their alt text)
  names = {}
  def slug(s): return (re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:48] or 'image')
  def pic(m):
      pre, kind, data, rest = m.group(1), m.group(2), m.group(3), m.group(4); rest = (' ' + pre.strip() if pre.strip() else '') + rest
      ext = {'png': 'png', 'jpeg': 'jpg', 'svg+xml': 'svg'}[kind]; raw = base64.b64decode(data)
      nm = re.search(r'data-n="([^"]*)"', rest); rest = re.sub(r' data-n="[^"]*"', '', rest)
      alt = re.search(r'alt="([^"]*)"', rest); n = nm.group(1) if nm else slug(html.unescape(alt.group(1))) if alt and alt.group(1) else 'logo-' + hashlib.md5(raw).hexdigest()[:6]
      while n in names and names[n] != raw: n += '-2'
      names[n] = raw; open(f'{OUT}/{lang}/img/{n}.{ext}', 'wb').write(raw)
      return f'<img src="img/{n}.{ext}"{rest}>'
  S = re.sub(r'<img ((?:[a-z-]+="[^"]*" )*)src="data:image/(png|jpeg|svg\+xml);base64,([A-Za-z0-9+/=]+)"([^>]*)>', pic, S)
  assert 'data:image' not in S, 'a picture left inline'

  # styles and script → assets
  css = re.search(r'<style>(.*?)</style>', S, re.S); open(f'{OUT}/assets/style.css', 'w').write(css.group(1).strip().replace('content:"  ✓ opened"', 'content:var(--opened,"  ✓ opened")').replace('.skip{position:absolute;left:-999px}', '.skip{position:absolute;inset-inline-start:12px;top:-999px}').replace('.skip:focus{left:12px;top:12px', '.skip:focus{top:12px').replace('border-left', 'border-inline-start') + '\n[dir=rtl] .sec>summary::before{transform:scaleX(-1)}\n[dir=rtl] .sec[open]>summary::before{transform:rotate(-90deg)}' + '\n')
  js = re.findall(r'<script>(.*?)</script>', S, re.S); assert len(js) == 1; BLK = "if(e.target.closest('.pdf')) e.preventDefault();"; assert BLK in js[0]  # the preview blocks the PDF link (no PDF there); the site must not
  if lang == 'en': open(f'{OUT}/assets/help.js', 'w').write(js_i18n(js[0].replace(BLK, "var pf=e.target.closest('.pdf'); if(pf && pf.getAttribute('href')==='#') e.preventDefault();")).strip() + '\n')
  S = S.replace(css.group(0), '<link rel="stylesheet" href="../assets/style.css">' + page_words(lang)).replace('<script>' + js[0] + '</script>', '<script src="../assets/help.js"></script>')
  S = re.sub(r'<select [^>]*id="lang"[^>]*>.*?</select>', lambda m: lang_select(lang, m.group(0)), S, count=1, flags=re.S)
  # not in search engines during the trial (remove on launch day), and the PDF button works on the site
  S, n = re.subn(r'<a aria-disabled="true" class="pdf" href="#" title="[^"]*">|<a class="pdf" href="#" aria-disabled="true" title="[^"]*">', f'<a class="pdf" href="../BonAutoFillPage-Help-{lang}.pdf" download title="{UI(lang, "Download the whole help as one PDF")}">', S); assert n == 1, 'PDF link'
  open(f'{OUT}/{lang}/index.html', 'w').write(S)

  # the printable guide: every tab shown, every topic open, no screen-only parts
  P = S.replace('<script src="../assets/help.js"></script>', '''<script src="../assets/help.js"></script>
<script>
// print.html: the whole help on one page for Ctrl+P → Save as PDF (file name: BonAutoFillPage-Help-en.pdf)
// Every section stays shown: a click on a contents link or the logo, or an address with #…, must not narrow it to one tab
document.body.classList.add('print');
function allOpen(){ document.querySelectorAll('section.tab').forEach(function(t){ t.hidden=false; }); document.querySelectorAll('details').forEach(function(d){ d.open=true; }); }
function goTo(){ allOpen(); var h=decodeURIComponent(location.hash.slice(1)).split('--'), el=h[0]&&(document.getElementById(h[1]?h[1]:'tab-'+h[0])||document.getElementById('tab-'+h[0])); if(el) el.scrollIntoView(); }
allOpen(); if(location.hash) setTimeout(goTo, 0);
window.addEventListener('hashchange', goTo); window.addEventListener('popstate', goTo); window.addEventListener('beforeprint', allOpen);
</script>''')
  P = re.sub(r'<title>([^<]*)</title>', lambda m: f'<title>{m.group(1)} · {UI(lang, "printable guide")}</title>', P, count=1)
  P = P.replace('<link rel="stylesheet" href="../assets/style.css">', '''<link rel="stylesheet" href="../assets/style.css">
<style>.tabs,.search,.theme,.promo,.exp,.tlw,.qbar,#res,.lang{display:none!important}section.tab{margin-bottom:24px}
@media print{section.tab{break-before:page}section.tab:first-of-type{break-before:auto}.pdf{display:none}}
.pnote{max-width:980px;margin:16px auto 0;padding:12px 16px;border-radius:12px;background:color-mix(in srgb,var(--accent) 10%,var(--card));font-size:15px}</style>''')
  P = P.replace('<div class="wrap" id="main" role="main">', '<p class="pnote no-print">' + UI(lang, 'To save the PDF: press <kbd>Ctrl</kbd> + <kbd>P</kbd> → Destination <b>Save as PDF</b> → More settings: <b>Background graphics</b> on → Save as <b>{}</b> in the help folder (next to <code>index.html</code>).').replace('{}', f'BonAutoFillPage-Help-{lang}.pdf') + '</p>\n<div class="wrap" id="main" role="main">', 1)
  open(f'{OUT}/{lang}/print.html', 'w').write(P)

  # the privacy policy as its own page (the Chrome Web Store needs one address that shows it without any script)
  priv = re.search(r'<section [^>]*id="tab-privacy"[^>]*>.*?</section>', S, re.S).group(0)
  priv = priv.replace('href="#faq--contact"', 'href="index.html#faq--contact"')
  priv = re.sub(r' hidden(="")?(?=[ >])', '', priv).replace('<details class="sec"', '<details class="sec" open')
  priv = re.sub(r'<div class="exp">.*?</div>', '', priv, count=1, flags=re.S)  # no script on this page: no Expand / Collapse
  logo = re.sub(r' data-go="start"', '', re.search(r'<a [^>]*class="brand".*?</a>', S, re.S).group(0)).replace('href="#start"', 'href="index.html"')
  foot = re.search(r'<footer.*?</footer>', S, re.S); foot = foot.group(0) if foot else ''
  open(f'{OUT}/{lang}/privacy.html', 'w').write(f'''<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang in RTL else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BonAutoFillPage · {UI(lang, 'Privacy policy')}</title>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header class="top">{logo}<div class="tools"><a class="pdf" href="index.html">{UI(lang, 'Open the help')}</a></div></header>
<div class="wrap" id="main" role="main">{priv}</div>
{foot}
</body>
</html>
''')

  # the old page addresses (v1.8–v1.9 help, and the extension's “Help for this screen”) open the right tab
  OLD = {'getting-started': 'start', 'start': 'start', 'saving': 'saving', 'saving-a-page': 'saving', 'filling': 'filling', 'filling-a-page': 'filling',
         'manager': 'manager', 'profiles': 'profiles', 'advanced': 'advanced', 'steps': 'advanced', 'import-csv': 'profiles', 'faq': 'faq', 'contact': 'faq--contact', 'whats-new': 'start'}
  for name, tab in OLD.items():
      open(f'{OUT}/{lang}/{name}.html', 'w').write(f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><title>BonAutoFillPage Help</title>
<meta http-equiv="refresh" content="0; url=index.html#{tab}"><link rel="canonical" href="index.html#{tab}"></head>
<body><p><a href="index.html#{tab}">BonAutoFillPage Help</a></p><script>location.replace('index.html#{tab}'+(location.hash&&location.hash.length>1?'':''));</script></body></html>
''')


for _l in DONE: build(_l)
for _l, _m in MISSING.items():
  json.dump(_m, open(f'/home/claude/help/i18n_help/missing_{_l}.json', 'w'), ensure_ascii=False, indent=0)
  print('MISSING', _l, len(_m['segments']), 'pieces', len(_m['attrs']), 'attributes')
# the site's front door: the visitor's language (your last choice, else the browser's, else English)
open(f'{OUT}/index.html', 'w').write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>BonAutoFillPage Help</title><meta http-equiv="refresh" content="1; url=en/index.html"></head>
<body style="font:16px system-ui,sans-serif;padding:40px">
<script>
// One folder per language (en/, hi/, …), all with the same file names.
var langs=LANGS_JSON, want=(navigator.languages||[navigator.language||'en']).map(function(l){ return l.slice(0,2).toLowerCase(); });
try{ var mine=localStorage.getItem('bon-help-lang'); if(mine) want.unshift(mine); }catch(x){}
var pick=want.filter(function(l){ return langs.indexOf(l)>-1; })[0]||'en';
location.replace(pick+'/index.html'+location.hash);
</script>
<p><a href="en/index.html">Open BonAutoFillPage Help</a></p></body></html>
'''.replace('LANGS_JSON', json.dumps(DONE)))
open(f'{OUT}/.nojekyll', 'w').write('')

# the tools that made it (help is rebuilt from these each version)
for f in ('build.py', 'versions.py', 'part3.py', 'part4.py', 'part5.py', 'part6.py', 'part7.py', 'make_site.py', 'shots2.py', 'crop2.py', 'seg.py', 'localize.py', 'shots_lang.py', 'crop_lang.py', 'tmcheck.py', 'i18n_help/merge.py', 'i18n_help/qa.py'):
    shutil.copy(f'/home/claude/help/{f}', f'{OUT}/tools/{os.path.basename(f)}')
os.makedirs(f'{OUT}/tools/i18n', exist_ok=True)
for L in DONE[1:]: shutil.copy(f'/home/claude/help/i18n_help/tm/{L}.json', f'{OUT}/tools/i18n/{L}.json')
open(f'{OUT}/SCREENSHOTS.md', 'w').write('# Help screenshots (v1.0.1)\n\nMade by Claude from the real extension with a made-up Demo profile (1280 × 860, English, light) — `tools/shots2.py` and `tools/crop2.py`. You don’t need to take any.\n\n' +
    '\n'.join(f'- `en/img/{n}`' for n in sorted(os.listdir(f'{OUT}/en/img'))) + '\n')
open(f'{OUT}/HELP-CHANGES.md', 'w').write(f'''# Help v1.0.2 r10 (14 Dec 2026) — for extension 1.0.2

- Versions: extension v1.0.2, help v1.0.2 r10 (header, footer, privacy page, PDFs).
- ❓ Help ▾ topic: the menu lists Help for this screen, Keyboard shortcuts, Getting started, Help in your language, About (“what’s new” was removed from the menu in an earlier version).
- Works with 1.0.2’s ❓ Help: each screen opens its own topic (e.g. #manager--page) in the extension’s language.

# Help {VER} r9 (14 Dec 2026) — live on the Chrome Web Store

- BonAutoFillPage 1.0.1 is on the Chrome Web Store: “Love it? ⭐ Rate us” now links to its reviews page, in every language.
- Search engines may now list the help (noindex removed).
- Settings → Language says 18 languages (English + 17), as the store lists.
- “Updated 14 Dec 2026” on every page.

# Help {VER} r8.3 (11 Dec 2026) — languages, batch 3 (all 17 done)

- 6 more languages: 日本語, 한국어, मराठी, தமிழ், తెలుగు, العربية (· beta until a person checks it). The help now comes in all 17 languages of the extension.
- العربية reads right to left, with mirrored screenshots of the Manager (profiles on the right) and left / right wording to match.
- Same full translation, screenshots and one PDF per language; button names match the extension in each language.

# Help {VER} r8.2 (11 Dec 2026) — languages, batch 2

- 5 more languages: Italiano, Bahasa Indonesia, Türkçe, Tiếng Việt, Русский (· beta until a person checks it). Same full translation and screenshots in each language, one PDF each.
- Sample checks (40 key safety and privacy sentences per language) on batches 1 and 2: 8 wordings fixed in batch 1 (e.g. “Setting it back to Ask is always free” now says it needs no password or PIN), 2 in batch 2.

# Help {VER} r8.1 (9 Dec 2026)

- Translated pages no longer show Chrome's “Translate this page?” prompt (English pages still can be translated, for languages not ready yet).
- Browsers load the new script and style after each release (version on their links).
- Page titles in each language.

# Help {VER} r8 (9 Dec 2026) — languages, batch 1

- The help in 6 more languages: हिन्दी, বাংলা, Español, Français, Deutsch, Português (· beta until a person checks it). Our own full translation (no machine translation), with the button names the extension itself uses.
- Every screenshot retaken in each language (the extension switched to that language, same Demo profile).
- Language list at the top of every page (next to ☀️ 🌙): only finished languages; picks your browser language on the first visit, then remembers your choice.
- One printable PDF per language (BonAutoFillPage-Help-<lang>.pdf).
- Settings topic: “This help is also available in other languages.”
- Checks: every segment translated, tags / keys / versions kept, glossary matches the extension, numbers kept, links, search in each language, phone width, light / dark, accessibility 0 issues.

# Help {VER} r7 (7 Dec 2026) — for BonAutoFillPage 1.0.1

- One tabbed help page (en/index.html), the same as the approved help preview: search in your own words with highlights and “Back to results”, 🔗 link to any topic, ☀️ 🌙 🌓 theme, glossary, troubleshooting checklist.
- New and updated topics: pin the extension, left / right clicks and menus, recording options, one job several ways, forms over several pages, 🔒 protected clicks and Ask / Auto, the fill bar, the save dialog, privacy (nothing leaves your device), permissions.
- Every picture retaken from 1.0.1 with one made-up Demo profile (Government, Travel, Online application); the right-click menu is a drawing with the current labels.
- 💎 Pro banner: “Pro is free — enjoy it all now.” · “⭐ Rate us” appears once the Chrome Web Store link is set (tools/part7.py, STORE).
- en/privacy.html: the privacy policy on its own page — use its address in the Chrome Web Store.
- The old page addresses (manager.html, saving.html …) still open the right tab.
- Search engines may list the help (noindex removed on launch day, 14 Dec 2026).
- Accessibility: 0 issues (axe-core), light and dark.
''')

# r8.1: translated pages say “don't offer Google Translate” (English stays translatable for languages not ready yet);
# a version on the script and style links so browsers load the new ones after each release
AV = 'r10'
STORE = 'https://chromewebstore.google.com/detail/bonautofillpage/dfdelemhechdhijfnbieaebelbpbdlca/reviews'
for d, _, fs in os.walk(OUT):
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); T = open(p).read(); L = os.path.relpath(d, OUT).split(os.sep)[0]
        T = T.replace('v1.0.1 r8</b>', f'v1.0.2 {AV}</b>').replace(' (r8) ·', f' ({AV}) ·')
        # r10: the help is for extension 1.0.2 (the hidden version history keeps its v1.0.1 headings)
        T = re.sub(r'(?<!<h3>)v1\.0\.1(?! RC| <small>)', 'v1.0.2', T)
        T = T.replace('<span class="love" hidden="">', '<span class="love">').replace('<span class="love" hidden>', '<span class="love">').replace('<a class="rate" href="" target="_blank" rel="noopener" hidden>', f'<a class="rate" href="{STORE}" target="_blank" rel="noopener">').replace('<a class="rate" hidden="" href=""', f'<a class="rate" href="{STORE}"')
        if L == 'en': T = T.replace('Getting started, what’s new, About.', 'Getting started, help in your language, About.').replace('Updated 9 Dec 2026', 'Updated 14 Dec 2026').replace('<b>Language</b>: 17 languages', '<b>Language</b>: 18 languages')
        T = T.replace('assets/help.js"', f'assets/help.js?v={AV}"').replace('assets/style.css"', f'assets/style.css?v={AV}"')
        if L in DONE[1:]:
            T, n = re.subn(r'<html(?![^>]*translate=)([^>]*)>', r'<html translate="no"\1>', T, count=1); assert n == 1, p
            hw = re.search(r'<small>(.*?)</small>', tm_load(L)['segments'].get(next(k for k in tm_load(L)['segments'] if 'class="brand"' in k), '')).group(1)
            T = T.replace('<title>BonAutoFillPage Help', f'<title>BonAutoFillPage {hw}' if L not in ('es', 'fr', 'pt') else f'<title>BonAutoFillPage · {hw}')
            T, n = re.subn(r'(<meta charset="utf-8"/?>)', r'\1<meta name="google" content="notranslate">', T, count=1); assert n == 1, p
        open(p, 'w').write(T)

# zip
Z = os.environ.get('HELPZIP', '/tmp/help-build.zip')
if os.path.exists(Z): os.remove(Z)
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in os.walk(OUT):
        for f in fs:
            p = os.path.join(d, f); z.write(p, os.path.relpath(p, os.path.dirname(OUT)))
print('zip', Z, os.path.getsize(Z), 'bytes'); print(sorted(os.listdir(f'{OUT}/en')))
