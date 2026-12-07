# Help 1.0.1: updates the help page (orig.html = help v1.9.7 r2) → new.html, for extension 1.0.1.
# Text sections are replaced whole; screenshots already in a section are kept through {FIG0}, {FIG1}… placeholders.
import re, base64, html

S = open('/home/claude/help/orig.html').read()
SH = '/home/claude/help/shots2/'
def img(f): return 'data:image/png;base64,' + base64.b64encode(open(SH + f, 'rb').read()).decode()
def fig(f, cap): return f'<figure class="shot"><img src="{img(f)}" alt="{html.escape(cap)}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
RCMENU = """<figure class="mock rcm" aria-label="Drawing: right-click on a web page → BonAutoFillPage → 💾 Save this page → Demo"><div class="bar"><span class="url">passportseva.example/passport.html</span><span class="ic" aria-hidden="true"><img src="ICO" alt="" width="20" height="20"></span></div>
<div class="rc" aria-hidden="true"><div class="m"><div>Back</div><div>Reload</div><hr><div class="on"><img src="ICO" alt="" width="16" height="16">BonAutoFillPage<i>›</i></div><hr><div>Inspect</div></div>
<div class="m"><div>🔎 Find &amp; fill… <s>Alt+Shift+F</s></div><div>⭐ Favourites<i>›</i></div><div>🕘 Recent<i>›</i></div><hr><div class="on">💾 Save this page<i>›</i></div><div>✍️ Fill this page<i>›</i></div><div>🔐 Lock / Unlock<i>›</i></div><div>🗂️ Open Manager</div></div>
<div class="m"><div>⚡ Quick save → Government (Demo) <s>Alt+Shift+S</s></div><hr><div class="on">📒 Demo<i>›</i></div></div>
<div class="m"><div>💾 Save here</div><div>＋ New folder here…</div><hr><div>📁 Government<i>›</i></div><div>📁 Travel<i>›</i></div><div>📁 Online application<i>›</i></div></div></div>
<figcaption>A drawing of the right-click menu: BonAutoFillPage → 💾 Save this page → your profile and folder. 📋 Paste &amp; fill and 👤 Fill my details appear at the top once you use them.</figcaption></figure>"""

def note(kind, title, text): return f'<div class="note {kind}"><b>{title}</b><p>{text}</p></div>'
FIGRE = r'<figure class="shot[^"]*">.*?</figure>'

def one(a, b):
    global S
    assert S.count(a) == 1, (a[:70], S.count(a)); S = S.replace(a, b)

def sec(sid, body, title=None):
    """Replace a section's body (and title); {FIGn} = the n-th screenshot that was in it."""
    global S
    m = re.search(r'(<details class="sec" id="' + re.escape(sid) + r'"[^>]*><summary><span class="st">)(.*?)(</span></summary><div class="sb">)(.*?)(</div></details>)', S, re.S)
    assert m, sid
    figs = re.findall(FIGRE, m.group(4), re.S)
    for i, f in enumerate(figs): body = body.replace('{FIG%d}' % i, f)
    assert '{FIG' not in body, sid
    S = S[:m.start(2)] + (title or m.group(2)) + m.group(3) + body + m.group(5) + S[m.end():]

def add_after(sid, new_id, title, body):
    global S
    m = re.search(r'<details class="sec" id="' + re.escape(sid) + r'".*?</div></details>', S, re.S)
    S = S[:m.end()] + f'\n<details class="sec" id="{new_id}"><summary><span class="st">{title}</span></summary><div class="sb">{body}</div></details>' + S[m.end():]

def swap_img(alt_start, f, cap):
    global S
    m = re.search(r'<figure class="shot[^"]*"><img src="data:image/png;base64,[A-Za-z0-9+/=]+" alt="' + re.escape(alt_start) + r'[^"]*"[^>]*>(?:<figcaption>.*?</figcaption>)?</figure>', S, re.S)
    assert m, alt_start
    S = S[:m.start()] + fig(f, cap) + S[m.end():]

# ── header
one('<span class="vchip">Extension <b>v1.9.7</b></span><span class="vchip">Help <b>v1.9.7 r2</b></span><span class="vchip">Updated 27 Nov 2026</span>',
    '<span class="vchip">Extension <b>v1.0.1</b></span><span class="vchip">Help <b>v1.0.1</b></span><span class="vchip">Updated 6 Dec 2026</span>')

# ── 🧭 Getting started
sec('start--install', '''<ol class="steps">
<li><b>Chrome Web Store</b>: open the BonAutoFillPage page and click <b>Add to Chrome</b>. Edge, Brave and other Chromium browsers can install from the same store.</li>
<li><b>Test build (unpacked):</b> open <code>chrome://extensions</code>, turn on <b>Developer mode</b>, click <b>Load unpacked</b> and choose the BonAutoFillPage folder.</li>
<li>Pin it: click the puzzle icon in the toolbar, then the pin next to BonAutoFillPage.</li>
</ol>''')
one('The <b>🧭 Getting started</b> button at the top of the Manager opens a checklist that ticks itself as you go.',
    '<b>Help ▾ → Getting started</b> in the Manager opens a checklist that ticks itself as you go.')
one('Hidden the 🧭 button? ⚙ Settings → <b>Getting started</b> brings it back.',
    'Closed the checklist? <b>Help ▾ → Getting started</b> brings it back, with your progress.')
swap_img('The Manager: profiles', 'manager.png', 'The Manager: your profiles and folders on the left, the Launchpad on the right')
swap_img('The 🧭 Getting started', 'getting-started.png', 'Help ▾ → Getting started: a checklist that ticks itself as you go')

# ── 💾 Save a page
sec('saving--save', '''<ol class="steps">
<li>Open the form in a normal tab and fill it in as usual. You don’t have to submit it.</li>
<li>Right-click anywhere on the page → <b>BonAutoFillPage</b> → <b>💾 Save this page</b> › choose the profile and folder.</li>
<li>The save dialog opens <b>on the page</b>, with the page dimmed behind it. Give it a friendly name. <b>Save to</b> shows the place you chose; change it there, or click <b>＋ New folder</b>.</li>
<li>Untick any field you don’t want to keep.</li>
<li>Click <b>Save</b> (or press Enter). <b>✕</b> or Esc closes it without saving.</li>
</ol>
{FIG0}{FIG1}''' + note('warn', 'Important', 'Nothing is saved unless you mean it. Only <b>Save</b> (✔️ when editing in the Manager) or Enter saves; Esc cancels. The dialog never asks for your password or PIN on a web page: if the profile is locked, unlock it from the toolbar icon first.'))
one('alt="The save window: name, Save to, and the list of fields to keep" loading="lazy"><figcaption>The save window: name, Save to, and the list of fields to keep</figcaption>',
    'alt="The save dialog: name, Save to, and the list of fields to keep" loading="lazy"><figcaption>The save dialog (on the page): name, Save to, and the list of fields to keep</figcaption>')

# ── one Demo profile in every picture (7 Dec 2026): the old pictures kept from the earlier help are retaken
swap_img('The save dialog', 'save-dialog.png', 'The save dialog (on the page): name, Save to, and the list of fields to keep')
swap_img('The toolbar pop-up', 'popup.png', 'The toolbar pop-up: this site’s saved pages, then ⭐ Favourites and 🕘 Recent')
swap_img('Creating a new profile', 'new-profile.png', 'Creating a new profile: name, password, PIN and an optional recovery question')
swap_img('Settings: Export', 'settings-menu.png', 'Settings ⚙: Export backup and Import backup (no sync — move with a backup file)')
m = re.search(r'<figure class="shot[^"]*"><img src="data:image/png;base64,[A-Za-z0-9+/=]+" alt="Right-click on a web form[^"]*"[^>]*>(?:<figcaption>.*?</figcaption>)?</figure>', S, re.S); assert m
S = S[:m.start()] + RCMENU + S[m.end():]

# ── ✍️ Fill a page
sec('filling--bar', '''<p>While a page fills, the <b>fill bar</b> at the bottom of the page shows where it is:
<b>Filling “Step 2 · Contact” · Page 2 of 4 · Step 5 of 7</b>, with <b>⏸ Pause</b> · <b>⏭ Skip</b> · <b>☰ Steps</b> · <b>✕ Stop</b>.</p>
<ul>
<li><b>⏸ Pause</b> stops after the box being typed; <b>▶ Resume</b> goes on. <kbd>Alt</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd> pauses or resumes; <kbd>Esc</kbd> stops.</li>
<li>Click a box, button or link, or type on the page, and it pauses by itself: <b>⏸ Paused: you took over</b>. Scrolling doesn’t pause it. A box you changed while paused is kept, not overwritten.</li>
<li><b>☰ Steps</b> opens the list of steps, grouped by page: ✓ filled, ⚠️ not found, ⏸ stopped there. Click a page to open or fold it.</li>
<li>Move the bar anywhere with its grip <b>⠿</b>; double-click the grip to put it back.</li>
<li>💎 Pro <b>👣 Step by step</b> pauses before every step, so you can check a new recording.</li>
</ul>
<p>At the end the bar stays until you’re done with it: <b>✓ 4 pages filled and sent</b> (or <b>Check and submit yourself</b> when you send it), with <b>Steps · 4 pages</b> and <b>✕ Close</b>.</p>''' +
    fig('bar-filled-sent.png', 'The finished bar with ▾ Steps open: every page ✓ with its count, “Steps · 4 pages”'), title='The fill bar: pause, skip, steps, stop')

sec('filling--final', '''<p>Before a click that may send or commit something, filling stops and asks:
<b>Next: ⚠️ Submit · ▶ Click it · ✕ Stop</b>. The default is to stop: waiting, Enter or Esc never clicks.</p>''' +
    fig('bar-asks-submit.png', 'The last page: “Next: ⚠️ Submit” waits for your ▶ Click it') + '''
<ul>
<li><b>Ask / Auto</b>: every click step has a small switch beside its value. <b>Ask</b> (grey) stops and waits for ▶; <b>Auto</b> (green) clicks by itself. Its tooltip says why a step asks.</li>
<li><b>🔒 Protected</b>: when you record a form, the click that sends it (Submit on the last page you typed in) is locked to <b>Ask</b>. Making a click safer (Auto → Ask) is always free; making it run by itself, or taking the lock off, needs the profile’s password or PIN.</li>
<li>It always asks for Submit, Pay, Confirm, Place order, Book, Apply, Delete, Transfer, Sign up… (in 18 languages), for a form’s send button, and for every click on the last page of a fill.</li>
<li><b>Payment pages</b> (card, CVV or UPI boxes) always ask, whatever the switch says.</li>
<li><b>Submit guard</b>: while filling, the page can’t send its form unless you approved that click. A page that sends by itself (on Enter, or when a box changes) shows <b>⛔ The page tried to send the form · Send it · Don’t send</b>.</li>
</ul>''' + fig('bar-page-sent.png', '⛔ The page tried to send the form by itself: Send it · Don’t send') +
    note('safe', '💎 Pro · a final click on Auto', 'Only behind a second lock (your password or PIN again) and a red danger alert. At fill time the bar counts down “⚠️ Submitting in 5 s · ✕ Stop”. It asks instead when you look away (another tab, the window minimised or covered, the screen locked), when a sensitive box was filled, a step wasn’t found, the page changed or shows an error, or on a payment page.') + '''
<h3>Real clicks, the Chrome way</h3><p>Clicks send the whole mouse sequence at the button’s spot, like a person. BonAutoFillPage never uses Chrome’s debugger and never bypasses captchas or “are you human” checks: you solve those, and filling goes on.</p>''',
    title='⚠️ Nothing final without your ▶ · 🔒 protected clicks')

add_after('filling--final', 'filling--chains', 'Forms over several pages', '''<p>A form recorded over several pages (💎 Pro recording) is saved as linked pages: <b>Step 1</b> → <b>Step 2</b> → … One <b>Open &amp; fill</b> runs them all.</p>''' +
    fig('filling.png', 'Page 2 of 4: the boxes it filled are outlined in green; the bar asks before Next') + '''
<ul>
<li>The bar shows <b>Page 2 of 4</b> and stays across the pages (<b>⏳ Going to page 3 of 4…</b> while the next one loads). A next page that opens in a new tab is followed.</li>
<li>A page that you send yourself keeps its bar: <b>✓ Page 1 of 4 filled · Submit to go on to page 2</b>.</li>
<li><b>The page changed under the fill</b> (you reloaded, went Back, or the site reloaded it): nothing is clicked on the new page. The same page is filled again; another page asks <b>⚠️ This isn’t “Step 2 · Contact” · ▶ Fill anyway</b>; another site stops: <b>The page went to another site: nothing more is filled there</b>.</li>
<li>Paused, step by step, or asking: a page change always asks first.</li>
<li>Each next page is checked before anything is typed (same site, its address or one of its boxes). A “Please wait…” page in between is waited for.</li>
</ul>''')

sec('filling--report', '''<p>The boxes it filled are outlined in green, and each step in <b>☰ Steps</b> shows how it went: <b>✓</b> filled, <b>⏭</b> skipped, <b>✋</b> kept (you had typed in it), <b>⚠️</b> not found.
At the end the bar says, for example, <b>⚠️ 1 step not found · Step 4</b>. If the site changed its form, click <b>🔄 Update saved entry</b> to save the page as it is now.</p>''')

# ── 🗂️ The Manager
sec('manager--page', '''<p>Selecting a page shows it in three parts: a header (name, web address, <b>Open &amp; fill</b>, ← → to go back and forward),
the list of steps, and cards for <b>Note</b>, <b>Address</b> and <b>Options</b>.</p>''' +
    fig('saved-page.png', 'A saved page: numbered steps, Ask / Auto on the Submit click, and 🔒 on it') + '''
<ul>
<li>Steps show as <b>Label</b> [Key], numbered 1, 2, 3… in the order they fill. Values are hidden: click the eye to show one.</li>
<li>A click step (👆) has its <b>Ask / Auto</b> switch; 🔒 means it is protected.</li>
<li><b>＋ Add ▾</b>: ⏺ Record on the page, 📋 Paste (copied steps) or ⌨ Type it. See Record on the page.</li>
<li>Hover a row to see when it was created and last modified.</li>
<li>Select a step, then ↑ ↓ (or <kbd>Alt</kbd> + <kbd>↑</kbd>/<kbd>↓</kbd>) to change the fill order, Edit or Delete.</li>
<li>🗒 <b>Note</b>: a private note on every page, never filled into web pages.</li>
</ul>''')

sec('manager--record', '''<p>Record a form simply by using it. Start from the toolbar icon → <b>⏺ Record</b>, or in the Manager select a page or folder → <b>＋ Add ▾ → ⏺ Record on the page</b>.</p>
<ol class="steps">
<li>The <b>Record</b> window asks where the steps go: <b>New page in…</b> (chosen when a profile is open), <b>Add to “…”</b> (an existing page), or <b>📋 Just copy</b> (nothing saved; paste them later with <kbd>Ctrl</kbd> + <kbd>V</kbd>). Click <b>⏺ Start recording</b>.</li>
<li>Use the form as usual. The record bar counts the steps: <b>● Page 2 · Recording · 6 steps</b>. Every box you change, every box you click into, and every click on a button, tab or link is recorded, in order.</li>
<li><b>☰ Steps</b> lists them by page: untick what you don’t want, or <b>📋 Copy</b> them. <b>↩ Undo step</b> (<kbd>Backspace</kbd>) removes the last one.</li>
<li>Press <b>✓ Done</b> (<kbd>Enter</kbd>). It saves straight away: <b>✓ Saved 4 pages to …</b> with <b>Open in Manager</b> and <b>Undo</b>. <b>✕ Cancel</b> (<kbd>Esc</kbd>) asks before throwing the steps away.</li>
</ol>''' + fig('record-steps.png', 'The record bar with ☰ Steps open: every recorded step, grouped by page') + '''
<ul>
<li>The recording never ends by itself (not after Submit, a “Sent” page or a new tab): only ✓ Done or ✕ Cancel.</li>
<li><b>Across pages</b> (💎 Pro): each new page of the form becomes the next linked page, named from its title. A link that opens a new tab is followed. In Basic one page is recorded: the bar says <b>New page: recording more pages · ✓ Done saves page 1</b>.</li>
<li>The click that sends the form is saved as <b>🔒 Ask</b> automatically (see Fill a page).</li>
<li>A page that sends its form by itself is noted on the bar, and that step is marked ⚠️.</li>
<li>One-time codes and captchas are never recorded; passwords are never kept in the recording draft.</li>
<li>📋 Paste steps into any page with <kbd>Ctrl</kbd> + <kbd>V</kbd>; 💎 Pro: right-click a folder → <b>📋 Paste as N pages</b>.</li>
</ul>''')

# ── 💎 Pro features
sec('advanced--switch', '''<p>The <b>Basic | 💎 Pro</b> switch is in the Manager’s top bar. 💎 Pro is free for everyone for now.</p>
<ul>
<li>Basic shows every 💎 Pro item too, greyed with a 💎 Pro chip. Using one explains it and offers <b>Switch to 💎 Pro</b>.</li>
<li>💎 Pro features: recording across pages and 📋 Paste as pages, 👣 step by step, Auto on a final click (behind a second lock), page options (auto-submit, next step, type slowly, close pop-ups), info cards and links, date tokens, formatted notes, editing click steps, readable export, Merge and safe key edit.</li>
<li>What you already set up keeps working in Basic: a saved multi-page form still fills page after page.</li>
<li>In 💎 Pro, a thin violet line under the top bar and a violet switch show the mode.</li>
</ul>''')
swap_img('A saved page with field steps', 'add-menu.png', '＋ Add ▾: ⏺ Record on the page, 📋 Paste copied steps, or ⌨ Type it')
sec('advanced--next-step', '''<p>Recording a form across pages links the pages for you. You can also link pages yourself: in a page’s <b>Options</b>, set <b>Next step</b> to the page that comes after it. Deleting a page in the middle joins the pages around it.</p>''')

# ── 🛡️ Privacy (matches the store’s privacy policy)
sec('privacy--stored', '''<p>Everything you save (web addresses, field names, values, notes, My details, info cards and settings) is stored
<b>only in your browser on your device</b>, encrypted (AES-GCM) with a key made from your profile password or PIN.
Without your password, PIN or recovery key, it can’t be read, including by us.</p>''')
sec('privacy--sent', '''<p><b>Nothing.</b> BonAutoFillPage has no account, no sign-in, no analytics, no tracking and no advertising, and it sends none of your data anywhere.
A page is read only while you save, record or fill it (while its bar is on the page), and what is read stays on your device.
Nothing is sold or shared. (Code for a possible later paid licence exists, but it is switched off and sends nothing.)</p>''')
sec('privacy--permissions', '''<table class="keys">
<tr><td>Read and change data on websites</td><td>To find the form boxes on the page you choose to save, record or fill, and to type your values back. Only when you ask.</td></tr>
<tr><td>Scripting</td><td>To put the fill and record bars on the page and type the values.</td></tr>
<tr><td>Storage, unlimited storage</td><td>To keep your encrypted profiles on your device (large ones too).</td></tr>
<tr><td>Web navigation</td><td>To follow a form to its next page (a new tab too) and to notice when a page changes under a fill, so nothing is clicked on the wrong page.</td></tr>
<tr><td>Context menus</td><td>The right-click menu.</td></tr>
<tr><td>Alarms and idle</td><td>Auto-lock after the time you set, or when the computer is idle or locked.</td></tr>
<tr><td>Offscreen document, clipboard write</td><td>Copying when you press Copy, and clearing a copied password after a short time.</td></tr>
<tr><td>Favicon</td><td>To show each site’s small icon in your tree.</td></tr>
<tr><td>Bookmarks (optional)</td><td>Asked for only if you open 🔖 Browser favourites. Read-only; your bookmarks never change.</td></tr>
</table>''')
sec('privacy--changes', '''<p>This is the privacy policy for the Chrome Web Store listing. If it changes, the new version is posted on this page with a new date (6 Dec 2026, version 1.0). Questions: see Contact.</p>''')

# ── 💬 Questions & help
add_after('faq--not-filled', 'faq--page-changed', '“⚠️ The page changed” or “This isn’t …”', '''<p>The page was reloaded or replaced while it was being filled (by you, Back, or the site). Nothing was clicked on the new page.
<b>▶ Fill here</b> fills it again; <b>✕ Stop</b> ends the fill. “This isn’t “Step 2 · Contact”” means another page is in front: check it, then <b>▶ Fill anyway</b> or Stop.</p>''')
add_after('faq--page-changed', 'faq--lock', 'Why does a 🔒 click ask for my PIN?', '''<p>🔒 marks the click that sends your form. Changing it to run by itself, or removing the lock, needs your password or PIN, so nobody can quietly make your form send itself. Setting it back to <b>Ask</b> is always free.</p>''')

one('Applies to BonAutoFillPage v1.9.3 · Last updated 22 November 2026', 'Applies to BonAutoFillPage v1.0.1 · Last updated 6 December 2026')
open('/home/claude/help/new_body.html', 'w').write(S)
print('ok', len(S))
