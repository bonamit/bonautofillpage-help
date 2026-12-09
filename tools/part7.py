# Help 1.0.1 r6: the new Pro wording, “Love it? ⭐ Rate us” (shown once the store link is set), no GitHub Issues link.
import re
S = open('/home/claude/help/new5.html').read()
STORE = ''   # the Chrome Web Store reviews link, set once the listing is approved (…/detail/<id>/reviews); empty = “Rate us” hidden
def one(a, b):
    global S
    assert S.count(a) == 1, (a[:70], S.count(a)); S = S.replace(a, b)
RATE = f'<a class="rate" href="{STORE}" target="_blank" rel="noopener"{"" if STORE else " hidden"}>⭐ Rate us</a>'
m = re.search(r'<aside class="promo".*?</aside>', S, re.S)
S = S[:m.start()] + f'''<aside class="promo" aria-label="💎 Pro is free"><span class="gem" aria-hidden="true">💎</span><div><b>Pro is free — enjoy it all now.</b>
<p>Everything you create is yours to keep, forever. Pro may later need a subscription, or stay free for good if it helps enough people.<span class="love"{"" if STORE else " hidden"}> Love it? {RATE}</span></p></div></aside>''' + S[m.end():]
one('</style>', '.promo .rate{font-weight:600;white-space:nowrap}\n</style>')
one('<b>💎 Pro is free for a limited time</b>: use it freely now. What you create while it’s free will always open and fill; after the free period, Pro features are available by subscription.',
    '<b>💎 Pro is free — enjoy it all now.</b> Everything you create is yours to keep, forever: it will always open and fill. Pro may later need a subscription, or stay free for good if it helps enough people.')
m = re.search(r'(<details class="sec" id="faq--contact"[^>]*><summary>.*?</summary><div class="sb">)(.*?)(</div></details>)', S, re.S)
S = S[:m.start(2)] + f'''<p>Found BonAutoFillPage useful, or have an idea? The best place to tell us is the <b>Reviews</b> section of its Chrome Web Store page{(" (" + RATE + ")") if STORE else ""}. We read every review.</p>
<p>A private <b>Send feedback</b> form inside the extension is coming in a later version.</p>
<div class="note warn"><b>Important</b><p>Never include passwords, form values or backup files in a review or message.</p></div>''' + S[m.end(2):]
one("'See Contact below; describe the page and what you expected. Never send passwords or backups.'" if False else 'See Contact below; describe the page and what you expected. Never send passwords or backups.',
    'See Contact below. Never share passwords, form values or backups.')
one('<span class="vchip">Help <b>v1.0.1 r5</b></span>', '<span class="vchip">Help <b>v1.0.1 r7</b></span>')
assert 'bonautofillpage-help/issues' not in S
S = S.replace('BonAutoFillPage v1.9.5 r1 help', 'BonAutoFillPage v1.0.1 help (r7)')
# r7: the extension starts at 1.0.x for users, so the old “since v1.9.x” marks in the topics go (Version history keeps them, hidden)
for a, b in [('<p><b>v1.9.6.</b> Keys act where you are', '<p>Keys act where you are'), ('<p><b>v1.9.6.</b> Folders open and close', '<p>Folders open and close'), ('<b>v1.9.6 · Edit what you see.</b>', '<b>Edit what you see.</b>')]:
  one(a, b)
import re as _re
S, n = _re.subn(r'<li>Items made before v1\.9\.3 show a created time marked <i>about</i>\.</li>', '', S); assert n == 1

# r7: privacy text — the right version, and a working Contact link (also on the standalone privacy page)
one('(6 Dec 2026, version 1.0). Questions: see Contact.', '(6 Dec 2026, version 1.0.1). Questions: see <a href="#faq--contact">Contact</a>.')

S = S.replace('This help site is in English for now; more languages will follow.', 'This help is also available in other languages: choose one at the top of the page.')
S = S.replace('Help <b>v1.0.1 r7</b>', 'Help <b>v1.0.1 r8</b>').replace('Updated 6 Dec 2026', 'Updated 9 Dec 2026').replace('v1.0.1 help (r7)', 'v1.0.1 help (r8)')
open('/home/claude/help/new6.html', 'w').write(S); print('ok')
