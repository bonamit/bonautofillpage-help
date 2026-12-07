# Help site v1.0.1 from the approved help artifact (new6.html): the same page, with styles, script and pictures as files.
#   index.html            → picks the visitor's language (English for now) and opens en/
#   en/index.html         → the help (identical to the artifact)
#   en/print.html         → every topic open, for Ctrl+P → Save as PDF → BonAutoFillPage-Help-en.pdf
#   en/privacy.html       → the privacy policy as its own page (the address for the Chrome Web Store)
#   en/<old page>.html    → the v1.8–v1.9 page addresses still work (the extension links to en/manager.html)
import re, base64, hashlib, os, shutil, html, zipfile
SRC = '/home/claude/help/new6.html'; OUT = '/home/claude/help/site/bonautofillpage-help'; VER = 'v1.0.1'
shutil.rmtree(OUT, ignore_errors=True); [os.makedirs(f'{OUT}/{d}', exist_ok=True) for d in ('assets', 'en/img', 'tools')]
S = open(SRC).read()

# pictures → files (named from their alt text)
names = {}
def slug(s): return (re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:48] or 'image')
def pic(m):
    kind, data, rest = m.group(1), m.group(2), m.group(3)
    ext = {'png': 'png', 'jpeg': 'jpg', 'svg+xml': 'svg'}[kind]; raw = base64.b64decode(data)
    alt = re.search(r'alt="([^"]*)"', rest); n = slug(html.unescape(alt.group(1))) if alt and alt.group(1) else 'logo-' + hashlib.md5(raw).hexdigest()[:6]
    while n in names and names[n] != raw: n += '-2'
    names[n] = raw; open(f'{OUT}/en/img/{n}.{ext}', 'wb').write(raw)
    return f'<img src="img/{n}.{ext}"{rest}>'
S = re.sub(r'<img src="data:image/(png|jpeg|svg\+xml);base64,([A-Za-z0-9+/=]+)"([^>]*)>', pic, S)
assert 'data:image' not in S, 'a picture left inline'

# styles and script → assets
css = re.search(r'<style>(.*?)</style>', S, re.S); open(f'{OUT}/assets/style.css', 'w').write(css.group(1).strip() + '\n')
js = re.findall(r'<script>(.*?)</script>', S, re.S); assert len(js) == 1; BLK = "if(e.target.closest('.pdf')) e.preventDefault();"; assert BLK in js[0]  # the preview blocks the PDF link (no PDF there); the site must not
open(f'{OUT}/assets/help.js', 'w').write(js[0].replace(BLK, "var pf=e.target.closest('.pdf'); if(pf && pf.getAttribute('href')==='#') e.preventDefault();").strip() + '\n')
S = S.replace(css.group(0), '<link rel="stylesheet" href="../assets/style.css">').replace('<script>' + js[0] + '</script>', '<script src="../assets/help.js"></script>')
# not in search engines during the trial (remove on launch day), and the PDF button works on the site
S = S.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
S = S.replace('<a class="pdf" href="#" aria-disabled="true" title="The PDF downloads from the published help site">', '<a class="pdf" href="../BonAutoFillPage-Help-en.pdf" download title="Download the whole help as one PDF">')
open(f'{OUT}/en/index.html', 'w').write(S)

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
</script>''').replace('<title>BonAutoFillPage Help</title>', '<title>BonAutoFillPage Help · printable guide</title>')
P = P.replace('<link rel="stylesheet" href="../assets/style.css">', '''<link rel="stylesheet" href="../assets/style.css">
<style>.tabs,.search,.theme,.promo,.exp,.tlw,.qbar,#res,.lang{display:none!important}section.tab{margin-bottom:24px}
@media print{section.tab{break-before:page}section.tab:first-of-type{break-before:auto}.pdf{display:none}}
.pnote{max-width:980px;margin:16px auto 0;padding:12px 16px;border-radius:12px;background:color-mix(in srgb,var(--accent) 10%,var(--card));font-size:15px}</style>''')
P = P.replace('<div class="wrap" id="main" role="main">', '<p class="pnote no-print">To save the PDF: press <kbd>Ctrl</kbd> + <kbd>P</kbd> → Destination <b>Save as PDF</b> → More settings: <b>Background graphics</b> on → Save as <b>BonAutoFillPage-Help-en.pdf</b> in the help folder (next to <code>index.html</code>).</p>\n<div class="wrap" id="main" role="main">')
open(f'{OUT}/en/print.html', 'w').write(P)

# the privacy policy as its own page (the Chrome Web Store needs one address that shows it without any script)
priv = re.search(r'<section class="tab" id="tab-privacy".*?</section>', S, re.S).group(0)
priv = re.sub(r' hidden(?=[ >])', '', priv).replace('<details class="sec"', '<details class="sec" open')
priv = re.sub(r'<div class="exp">.*?</div>', '', priv, count=1, flags=re.S)  # no script on this page: no Expand / Collapse
logo = re.search(r'<a class="brand".*?</a>', S, re.S).group(0).replace('href="#start" data-go="start"', 'href="index.html"')
foot = re.search(r'<footer.*?</footer>', S, re.S); foot = foot.group(0) if foot else ''
open(f'{OUT}/en/privacy.html', 'w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BonAutoFillPage · Privacy policy</title>
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header class="top">{logo}<div class="tools"><a class="pdf" href="index.html">Open the help</a></div></header>
<div class="wrap" id="main" role="main">{priv}</div>
{foot}
</body>
</html>
''')

# the old page addresses (v1.8–v1.9 help, and the extension's “Help for this screen”) open the right tab
OLD = {'getting-started': 'start', 'start': 'start', 'saving': 'saving', 'saving-a-page': 'saving', 'filling': 'filling', 'filling-a-page': 'filling',
       'manager': 'manager', 'profiles': 'profiles', 'advanced': 'advanced', 'steps': 'advanced', 'import-csv': 'profiles', 'faq': 'faq', 'contact': 'faq--contact', 'whats-new': 'start'}
for name, tab in OLD.items():
    open(f'{OUT}/en/{name}.html', 'w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>BonAutoFillPage Help</title>
<meta http-equiv="refresh" content="0; url=index.html#{tab}"><link rel="canonical" href="index.html#{tab}"></head>
<body><p><a href="index.html#{tab}">BonAutoFillPage Help</a></p><script>location.replace('index.html#{tab}'+(location.hash&&location.hash.length>1?'':''));</script></body></html>
''')

# the site's front door: the visitor's language (English for now)
open(f'{OUT}/index.html', 'w').write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>BonAutoFillPage Help</title><meta http-equiv="refresh" content="1; url=en/index.html"></head>
<body style="font:16px system-ui,sans-serif;padding:40px">
<script>
// One folder per language (en/, …). Only English exists yet; others will join with the same file names.
var langs=['en'], want=(navigator.languages||[navigator.language||'en']).map(function(l){ return l.slice(0,2).toLowerCase(); });
var pick=want.filter(function(l){ return langs.indexOf(l)>-1; })[0]||'en';
location.replace(pick+'/index.html'+location.hash);
</script>
<p><a href="en/index.html">Open BonAutoFillPage Help</a></p></body></html>
''')
open(f'{OUT}/.nojekyll', 'w').write('')

# the tools that made it (help is rebuilt from these each version)
for f in ('build.py', 'versions.py', 'part3.py', 'part4.py', 'part5.py', 'part6.py', 'part7.py', 'make_site.py', 'shots2.py', 'crop2.py'):
    shutil.copy(f'/home/claude/help/{f}', f'{OUT}/tools/{f}')
open(f'{OUT}/SCREENSHOTS.md', 'w').write('# Help screenshots (v1.0.1)\n\nMade by Claude from the real extension with a made-up Demo profile (1280 × 860, English, light) — `tools/shots2.py` and `tools/crop2.py`. You don’t need to take any.\n\n' +
    '\n'.join(f'- `en/img/{n}`' for n in sorted(os.listdir(f'{OUT}/en/img'))) + '\n')
open(f'{OUT}/HELP-CHANGES.md', 'w').write(f'''# Help {VER} (7 Dec 2026) — for BonAutoFillPage 1.0.1

- One tabbed help page (en/index.html), the same as the approved help preview: search in your own words with highlights and “Back to results”, 🔗 link to any topic, ☀️ 🌙 🌓 theme, glossary, troubleshooting checklist.
- New and updated topics: pin the extension, left / right clicks and menus, recording options, one job several ways, forms over several pages, 🔒 protected clicks and Ask / Auto, the fill bar, the save dialog, privacy (nothing leaves your device), permissions.
- Every picture retaken from 1.0.1 with one made-up Demo profile (Government, Travel, Online application); the right-click menu is a drawing with the current labels.
- 💎 Pro banner: “Pro is free — enjoy it all now.” · “⭐ Rate us” appears once the Chrome Web Store link is set (tools/part7.py, STORE).
- en/privacy.html: the privacy policy on its own page — use its address in the Chrome Web Store.
- The old page addresses (manager.html, saving.html …) still open the right tab.
- noindex on every page during the trial: remove it on launch day.
- Accessibility: 0 issues (axe-core), light and dark.
''')

# zip
Z = '/mnt/user-data/outputs/bonautofillpage-help-v1.0.1.zip'
if os.path.exists(Z): os.remove(Z)
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in os.walk(OUT):
        for f in fs:
            p = os.path.join(d, f); z.write(p, os.path.relpath(p, os.path.dirname(OUT)))
print('zip', Z, os.path.getsize(Z), 'bytes'); print(sorted(os.listdir(f'{OUT}/en')))
