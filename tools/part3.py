# Help 1.0.1 r2: pin the icon, clicks and menus, recording options, one job several ways, and the “💎 Pro is free for now” notice.
import re
S = open('/home/claude/help/new.html').read()
def one(a, b):
    global S
    assert S.count(a) == 1, (a[:70], S.count(a)); S = S.replace(a, b)
def add_after(sid, new_id, title, body):
    global S
    m = re.search(r'<details class="sec" id="' + re.escape(sid) + r'".*?</div></details>', S, re.S); assert m, sid
    S = S[:m.end()] + f'\n<details class="sec" id="{new_id}"><summary><span class="st">{title}</span></summary><div class="sb">{body}</div></details>' + S[m.end():]
def table(rows, head=None):
    h = ('<tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>') if head else ''
    return '<div class="tw"><table class="keys grid">' + h + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'
K = lambda *k: ' + '.join(f'<kbd>{x}</kbd>' for x in k)

ICO_URI = 'data:image/png;base64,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'
# ── styles: the notice, table headers, the drawn toolbar
one('</style>', '''.promo{display:flex;gap:12px;align-items:flex-start;max-width:980px;margin:16px auto 0;padding:14px 18px;border-radius:14px;
  background:linear-gradient(135deg,color-mix(in srgb,#7d4cdb 14%,var(--card)),color-mix(in srgb,#0071e3 10%,var(--card)));border:1px solid color-mix(in srgb,#7d4cdb 35%,var(--line))}
.promo .gem{font-size:22px;line-height:1.2}.promo b{display:block;font-size:15px}.promo p{margin:2px 0 0;font-size:14.5px;color:var(--ink)}
@media (max-width:820px){.promo{margin:12px 12px 0}}
table.keys.grid th{text-align:left;font-size:13px;color:var(--sub);font-weight:600;padding:6px 10px;border-bottom:1px solid var(--line)}
table.keys.grid td:first-child{white-space:normal;width:24%}
.mock{margin:16px 0;max-width:460px;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--card);box-shadow:0 4px 18px rgba(0,0,0,.08);font-size:14px}
.mock .bar{display:flex;align-items:center;gap:10px;padding:8px 12px;background:var(--soft);border-bottom:1px solid var(--line)}
.mock .url{flex:1;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:4px 12px;color:var(--sub);font-size:13px}
.mock .ic{width:26px;height:26px;border-radius:7px;display:grid;place-items:center;border:1px solid var(--line);background:var(--card)}
.mock .ic.on{outline:2px solid var(--accent);outline-offset:1px}.mock .ic img,.mock .panel img{display:block;border-radius:5px}
.mock .panel{margin:8px 12px 12px auto;width:270px;border:1px solid var(--line);border-radius:10px;background:var(--card);box-shadow:0 6px 20px rgba(0,0,0,.12)}
.mock .panel div{display:flex;align-items:center;gap:8px;padding:8px 12px}.mock .panel div+div{border-top:1px solid var(--line)}
.mock .panel .t{font-weight:600;color:var(--sub);font-size:12px}.mock .pin{margin-left:auto;color:var(--accent);font-weight:700}
@media (max-width:620px){table.keys.grid{min-width:560px}}
.mock.rcm{max-width:100%}.mock .rc{display:flex;flex-wrap:nowrap;overflow-x:auto;align-items:flex-start;gap:0;padding:12px 12px 14px;font-size:12px}
.mock .rc .m{flex:none;min-width:120px;margin:0 -2px 0 0;padding:4px 0;border:1px solid var(--line);border-radius:8px;background:var(--card);box-shadow:0 6px 18px rgba(0,0,0,.14)}
.mock .rc .m:nth-child(2){margin-top:72px}.mock .rc .m:nth-child(3){margin-top:174px}.mock .rc .m:nth-child(4){margin-top:206px;margin-left:-48px}
.mock .rc .m div{display:flex;align-items:center;gap:6px;padding:4px 10px;white-space:nowrap}.mock .rc .m div.on{background:#0a5cc2;color:#fff}
.mock .rc i{margin-left:auto;padding-left:14px;font-style:normal;opacity:.7}.mock .rc s{margin-left:auto;padding-left:14px;text-decoration:none;opacity:.65;font-size:12px}
.mock .rc hr{border:0;border-top:1px solid var(--line);margin:4px 0}.mock .rc img{border-radius:3px}
.mock figcaption{padding:0 12px 10px;color:var(--sub);font-size:13px}
</style>''')

# ── the notice: on every tab, under the tab bar
PRO = '''<aside class="promo" role="note" aria-label="💎 Pro is free for now"><span class="gem" aria-hidden="true">💎</span><div><b>💎 Pro is free for a limited time</b>
<p>Every Pro feature is open to everyone right now, so make the most of it: record forms across pages, run steps one by one, and set up info cards and page options. Everything you create during the free period stays yours: it will always open and fill, with or without a subscription. When the free period ends, the Pro features will be available by subscription.</p></div></aside>'''
one('<div class="wrap" id="main">', PRO + '\n<div class="wrap" id="main">')

# ── 🧭 Getting started: pin, clicks and menus
add_after('start--install', 'start--pin', 'Pin BonAutoFillPage to the toolbar', '''<p>Chrome hides new extensions behind the puzzle icon. Pin BonAutoFillPage once and its icon stays in the toolbar, one click away on every site.</p>
<ol class="steps">
<li>Click the <b>Extensions</b> icon (the puzzle piece) at the right of the address bar.</li>
<li>Find <b>BonAutoFillPage</b> in the list and click the <b>pin</b> next to it.</li>
<li>The icon now sits in the toolbar. To move it, drag it left or right; to unpin it, right-click it → <b>Unpin</b>.</li>
</ol>
<figure class="mock" aria-label="Drawing: the Extensions menu with the pin next to BonAutoFillPage"><div class="bar"><span class="url">apply.example/flow/1.html</span><span class="ic" aria-hidden="true">🧩</span><span class="ic on" aria-hidden="true"><img src="ICO" alt="" width="20" height="20"></span></div>
<div class="panel"><div class="t">Extensions</div><div><img src="ICO" alt="" width="20" height="20"> <span>BonAutoFillPage</span><span class="pin" aria-hidden="true">📌</span></div><div>🧩 <span>Other extension</span><span class="pin" style="opacity:.3" aria-hidden="true">📌</span></div></div>
<figcaption>A drawing of Chrome’s Extensions menu: click the pin next to BonAutoFillPage.</figcaption></figure>
<p><b>What the icon tells you.</b> Point at it to see its tooltip: how many pages are saved for the site you’re on, or <b>🔒 locked</b> when all profiles are locked. On pages where extensions can’t work (the Chrome Web Store, <code>chrome://</code> pages) it says <b>Can’t save or fill this page</b>.</p>''')

add_after('start--pin', 'start--clicks', 'Left-click, right-click: what each does', '''<p>BonAutoFillPage follows one simple rule: a <b>left-click</b> does the obvious thing, a <b>right-click</b> shows everything you can do there.</p>''' +
table([
 ['<b>Toolbar icon</b>', 'Opens the pop-up: this site’s saved pages, ⭐ Favourites and 🕘 Recent. Type to search; Enter fills. (Same as ' + K('Alt', 'Shift', 'F') + '.)', 'The BonAutoFillPage menu: Favourites, Recent, 💾 Save this page, ✍️ Fill this page, 🔐 Lock / Unlock, 🗂️ Open Manager. Works even where a site blocks right-click.'],
 ['<b>A web page</b>', 'Nothing changes: the page works as usual.', 'BonAutoFillPage → 📋 Paste &amp; fill (after Copy for filling), 🔎 Find &amp; fill…, 👤 Fill my details, ⭐ Favourites, 🕘 Recent, 💾 Save this page (with ⚡ Quick save), ✍️ Fill this page, 🔐 Lock / Unlock, 🗂️ Open Manager.'],
 ['<b>Profile</b> in the Manager', 'Opens it (asks for the password or PIN if locked); › / ⌄ folds it.', 'New folder, New My details card, New info card, Sort A–Z, Move up / down, Colour…, Lock / Unlock, Export this profile…, Export as readable file…, Profile settings, Delete this profile…'],
 ['<b>Folder</b>', 'Shows its contents on the right.', 'New folder, New My details card, New info card, Rename, Colour tag…, Copy, Cut, Paste, Duplicate, Sort A–Z, Move up / down, ☆ Favourite, Properties, Delete…'],
 ['<b>Page</b>', 'Shows its steps on the right. Double-click (or ' + K('F2') + ') renames.', 'Open &amp; fill, 📋 Copy for filling, Rename, Colour tag…, Copy, Cut, Paste, Duplicate, Move up / down, ☆ Favourite, Properties, Delete…'],
 ['<b>Several pages</b> (' + K('Ctrl') + '+click or ' + K('Shift') + '+click)', 'Adds to or extends the selection.', 'What works for all of them: Copy, Cut, Delete N pages.'],
 ['<b>A step</b> (a row of a page)', 'Selects it; double-click edits it.', 'Edit, Duplicate field, Use / Don’t use when filling, Click without asking / Ask before clicking, Re-link to the page…, Paste, Properties, Delete field…'],
 ['<b>The fill or record bar</b>', 'Its buttons do what they say; the grip ⠿ moves the bar; double-click the grip to put it back.', '—'],
], ['Where', 'Left-click', 'Right-click']) + '''<p>Every item has a tooltip: rest the mouse on it to see what it does and its keyboard shortcut. Items marked <span class="badge a">💎 Pro</span> are shown in Basic too, greyed.</p>''')

# ── 🗂️ The Manager: one job, several ways
add_after('manager--undo', 'manager--ways', 'One job, several ways', '''<p>Most jobs can be done from the menu, a button or the keyboard. Use whichever is nearest; they all do the same thing and all can be undone with ''' + K('Ctrl', 'Z') + '''.</p>''' +
table([
 ['<b>Delete</b> a page, folder or card', 'Right-click → <b>Delete…</b> · the right pane’s ⋯ menu → <b>Delete</b> · select it and press ' + K('Delete') + '. Each asks before deleting.'],
 ['Delete <b>at once</b> (Shift+Delete)', K('Shift', 'Delete') + ', or hold ' + K('Shift') + ' and click any <b>Delete</b>: no question, and the message offers <b>↩ Undo</b>.'],
 ['Delete <b>several pages</b>', K('Ctrl') + '+click or ' + K('Shift') + '+click the pages (in one folder), then right-click → <b>Delete N pages</b>, the <b>Delete N pages</b> button on the right, or ' + K('Delete') + ' (' + K('Shift', 'Delete') + ' at once).'],
 ['Delete <b>steps</b> of a page', 'Select the rows, then <b>Delete</b> above the list, ' + K('Delete') + ', or right-click → <b>Delete field…</b>'],
 ['Delete a <b>profile</b>', 'Right-click the profile → <b>Delete this profile…</b> It always asks for its password, PIN or recovery key, then its name. (' + K('Shift') + ' doesn’t skip this.)'],
 ['<b>Undo / Redo</b>', K('Ctrl', 'Z') + ' / ' + K('Ctrl', 'Y') + ', the ↶ ↷ buttons (their ▾ lists jump back several steps), or <b>Undo</b> on the message that appears.'],
 ['<b>Rename</b>', 'Right-click → <b>Rename</b> · double-click the name · ' + K('F2') + ' · ✏️ next to the name on the right.'],
 ['<b>Move</b>', 'Drag it in the tree · ' + K('Alt', '↑') + ' / ' + K('Alt', '↓') + ' · right-click → <b>Move up / down</b> · <b>Cut</b> (' + K('Ctrl', 'X') + ') then <b>Paste</b> (' + K('Ctrl', 'V') + ') into another folder.'],
 ['<b>Copy</b>', 'Right-click → <b>Copy</b> or <b>Duplicate</b> · ' + K('Ctrl', 'C') + ' then ' + K('Ctrl', 'V') + '.'],
 ['<b>Fill</b> a page', 'Toolbar icon → choose it · right-click the web page → <b>✍️ Fill this page</b> · ' + K('Alt', 'Shift', 'F') + ' · Manager → <b>Open &amp; fill</b> · <b>📋 Copy for filling</b> then right-click the web page → <b>Paste &amp; fill</b> · ⭐ Favourites or 🕘 Recent in the menu.'],
 ['<b>Save</b> a page', 'Right-click the web page → <b>💾 Save this page</b> → a folder → <b>Save here</b> · <b>⚡ Quick save</b> (' + K('Alt', 'Shift', 'S') + ') into the last place you used.'],
 ['<b>Record</b>', 'Toolbar icon → <b>⏺ Record</b> · Manager → <b>＋ Add ▾ → ⏺ Record on the page</b> · a shortcut you set yourself in <code>chrome://extensions/shortcuts</code>.'],
 ['<b>Lock</b>', '<b>Lock all</b> in the Manager · right-click the toolbar icon → <b>🔐 Lock / Unlock</b> · right-click a profile → <b>Lock this profile</b> · auto-lock after the time you set.'],
], ['Job', 'Ways to do it']))

# ── ⏺ Recording options (after Record on the page)
add_after('manager--record', 'manager--record-options', 'Recording options at a glance', table([
 ['<b>Where it goes</b> (Record window)', '<b>New page in…</b> a folder you choose, named from the page title (the default when a profile is open) · <b>Add to “…”</b> an existing page, after its last step · <b>📋 Just copy</b>: nothing is saved; paste the steps later with ' + K('Ctrl', 'V') + '.'],
 ['<b>What is recorded</b>', 'Boxes you change (with their value) · boxes you click into and leave (the box only, no value) · clicks on buttons, links, tabs and menus. Never: one-time codes, captchas, file uploads, scrolling.'],
 ['<b>On the bar</b>', '<b>☰ Steps</b> (tick or untick steps and pages) · <b>✓ Done</b> (' + K('Enter') + ') · <b>↩ Undo step</b> (' + K('Backspace') + ') · <b>✕ Cancel</b> (' + K('Esc') + ', asks first) · the grip ⠿ to move it.'],
 ['<b>In ☰ Steps</b>', '<b>📋 Copy</b> the ticked steps; tick <b>Include values</b> to copy values too (cleared from the clipboard after 30 seconds; hidden values are never copied).'],
 ['<b>Pages</b>', 'Basic: one page (the bar says when a new page starts). <span class="badge a">💎 Pro</span>: every page of the form, linked in order; a page in a new tab is followed.'],
 ['<b>Clicks after saving</b>', 'Saved as <b>Ask</b>; the click that sends the form also gets <b>🔒</b>. Change a click to <b>Auto</b> with its switch once you trust it.'],
 ['<b>Where to start</b>', 'Toolbar icon → ⏺ Record · Manager → ＋ Add ▾ → ⏺ Record on the page · your own shortcut.'],
], ['Option', 'What it does']))

# ── 💎 Pro tab: the same notice at the top of the tab
one('<p>The <b>Basic | 💎 Pro</b> switch is in the Manager’s top bar. 💎 Pro is free for everyone for now.</p>',
    '<p>The <b>Basic | 💎 Pro</b> switch is in the Manager’s top bar. <b>💎 Pro is free for a limited time</b>: use it freely now. What you create while it’s free will always open and fill; after the free period, Pro features are available by subscription.</p>')

# ── Help version
one('<span class="vchip">Help <b>v1.0.1</b></span>', '<span class="vchip">Help <b>v1.0.1 r2</b></span>')
S = S.replace('src="ICO"', 'src="' + ICO_URI + '"')
open('/home/claude/help/new2.html', 'w').write(S); print('ok', len(S))
