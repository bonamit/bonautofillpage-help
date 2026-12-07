# Help 1.0.1: the Version history and features tab → the 1.0.x line and the two before it (1.9.x, 1.8.x). Newest first.
import re
S = open('/home/claude/help/new_body.html').read()
B = '<span class="badge b">Basic</span>'; A = '<span class="badge a">💎 Pro</span>'
KD = {'add': ('k-add', 'Added'), 'chg': ('k-chg', 'Changed'), 'del': ('k-del', 'Removed')}
def li(kind, tier, text): k, w = KD[kind]; return f'<li data-kind="{kind}" data-tier="{tier}"><span class="kd {k}">{w}</span>{B if tier == "B" else A} {text}</li>'
def ver(v, date, items): return f'<div class="ver"><h3>{v} <small>{date}</small></h3><ul class="chg">' + ''.join(li(*x) for x in items) + '</ul></div>'

V10 = [
 ver('v1.0.1', '6 Dec 2026', [('chg', 'B', 'First Chrome Web Store release: the same as 1.0.1 RC2.')]),
 ver('v1.0.1 RC2', '5 Dec 2026', [
  ('chg', 'A', 'The Auto countdown on a final click never sends while you can’t see the page (another tab, window minimised or covered, screen locked): it asks instead.'),
  ('chg', 'B', 'Messages on the bars are shown in full: the bar grows with its text and wraps to a second line.'),
  ('chg', 'B', 'The finished fill bar marks every page ✓ (or ⚠️, or ⏸ where you stopped) with its count, and reads “Steps · 4 pages”.')]),
 ver('v1.0.0 RC1', '5 Dec 2026', [
  ('chg', 'B', 'Reload or Back while a page is being typed: the page is filled again (or it asks); it is never sent with empty boxes.'),
  ('chg', 'B', 'Typing and clicks go only into the page they were meant for; a page on another site gets nothing.'),
  ('chg', 'B', 'A Confirm page is never sent twice; a landing page without a form leads on to page 1.'),
  ('chg', 'B', 'Basic records one page, with a clear message on the bar.'),
  ('chg', 'B', 'Record window: “New page in…” is chosen when a profile is open (📋 Just copy when all are locked).'),
  ('chg', 'B', 'List boxes keep a clean label (“State”, not “State Choose West Bengal…”).'),
  ('add', 'B', 'Privacy policy and store listing: nothing leaves your device.')]),
]
V19_NEW = [
 ver('v1.9.13', '4 Dec 2026', [
  ('chg', 'B', '🔒 goes on the click that sends the form (Submit), never on a link to the next page (Review, Continue).'),
  ('chg', 'B', 'Making a click safer (Auto → Ask) is free; a page that changes under a fill is never clicked or sent.'),
  ('chg', 'B', 'Deleting a middle page of a multi-page form joins the pages around it; ▾ Steps pages open and fold.')]),
 ver('v1.9.12', '3 Dec 2026', [
  ('del', 'B', 'The weekly licence check: nothing is sent from your device.'),
  ('chg', 'B', 'Closing a tab mid-fill ends its fill; the ⛔ question stays until you answer it.')]),
 ver('v1.9.11.1', '3 Dec 2026', [
  ('chg', 'B', 'Forms whose next page opens in a new tab carry on; a click that leads to another site stops the fill there.'),
  ('chg', 'B', 'A press on the bar counts only while the bar is really seen (pages can’t hide or cover it to trick you).')]),
 ver('v1.9.11', '2 Dec 2026', [
  ('add', 'B', '🔒 Protected clicks: making one run by itself, or removing the lock, needs your password or PIN.'),
  ('add', 'B', '▾ Steps grouped by page across a multi-page fill.')]),
 ver('v1.9.10', '1 Dec 2026', [
  ('add', 'B', 'Choose several pages (Ctrl+click, Shift+click); Shift+Delete deletes at once, with Undo.'),
  ('chg', 'B', 'The fill bar stays between pages: “⏳ Going to page 2 of 4…”.')]),
 ver('v1.9.9', '30 Nov 2026', [
  ('add', 'B', 'One record bar and one fill bar, each with everything in it; move them with the grip ⠿.'),
  ('chg', 'B', 'Fail-safe recording (kept after every step) and filling (each next page checked first).')]),
 ver('v1.9.8', '29 Nov 2026', [
  ('add', 'B', '← → Back and Forward between the things you selected, with ▾ lists.'),
  ('add', 'A', 'Auto on a ⚠️ final click: a second lock, a red danger alert and a 5-second countdown.'),
  ('add', 'B', 'Save as a dialog on the web page; your password or PIN is never typed on a web page.'),
  ('chg', 'B', 'Multi-page fills show “Page 1 of 2”; Pause and Step by step act box by box; a box you typed in yourself is kept.'),
  ('chg', 'B', 'The eye before every hidden value; names checked as you type everywhere.')]),
]

T = re.search(r'<section class="tab" id="tab-versions".*?</section>', S, re.S); v = T.group(0)
# version lines: a new 1.0.x line first, the new 1.9.x versions on top of that line, 1.7.x dropped
sec10 = '<details class="sec" open><summary><span class="st">Version line v1.0.x</span></summary><div class="sb">' + ''.join(V10) + '</div></details>\n'
i = v.index('<details class="sec" open><summary><span class="st">Version line v1.9.x</span></summary><div class="sb">')
v = v[:i] + sec10 + v[i:]
k = '<span class="st">Version line v1.9.x</span></summary><div class="sb">'; j = v.index(k) + len(k)
v = v[:j] + ''.join(V19_NEW) + v[j:]
m = re.search(r'<details class="sec"( open)?><summary><span class="st">Version line v1\.7\.x</span>.*?</div></details>\n?', v, re.S); assert m
v = v[:m.start()] + v[m.end():]
# the feature table: columns v1.0.x · v1.9.x · v1.8.x
v = v.replace('<th>v1.9.x</th><th>v1.8.x</th><th>v1.7.x</th>', '<th>v1.0.x</th><th>v1.9.x</th><th>v1.8.x</th>')
CELL = {'m-new': '＋ New', 'm-chg': '✎ Changed', 'm-del': '✕ Dropped', 'm-yes': '✓', 'm-no': '—'}
def td(c): return f'<td class="{c}">{CELL[c]}</td>'
def row(tier, name, cells): return f'<tr data-tier="{tier}"><td>{name} {B if tier == "B" else A}</td>' + ''.join(td(c) for c in cells) + '</tr>'
CHG10 = {'⏺ Recorder: picks, clicks, steps clipboard, toolbar recording': 'm-chg', '⏺ Record on the page': 'm-chg'}
def redo(m):
  tier, name, rest = m.group(1), m.group(2), m.group(3)
  old = re.findall(r'<td class="([\w-]+)">', rest)
  c10 = CHG10.get(name, 'm-yes' if old[0] in ('m-new', 'm-chg', 'm-yes') else 'm-no')
  cells = [c10, old[0], old[1]]
  return '' if cells == ['m-no'] * 3 else row(tier, name, cells)
v = re.sub(r'<tr data-tier="(\w)"><td>(.*?) <span class="badge[^>]*>[^<]*</span></td>(.*?)</tr>', redo, v)
NEW = [row('B', '🔒 Protected clicks and Ask / Auto on each click', ['m-chg', 'm-new', 'm-no']),
       row('B', 'One fill bar: pause, skip, ▾ Steps by page, stop', ['m-chg', 'm-new', 'm-no']),
       row('B', 'Forms over several pages, safe on reload and Back', ['m-chg', 'm-new', 'm-no']),
       row('A', 'Recording across pages, 📋 Paste as pages, 👣 step by step', ['m-yes', 'm-new', 'm-no']),
       row('A', 'Auto on a final click (second lock, countdown)', ['m-chg', 'm-new', 'm-no']),
       row('B', 'Save as a dialog on the page', ['m-yes', 'm-new', 'm-no']),
       row('B', '← → Back / Forward, the eye, theme switch', ['m-yes', 'm-new', 'm-no']),
       row('B', 'Weekly licence check (network)', ['m-no', 'm-del', 'm-yes'])]
v = v.replace('<tbody>', '<tbody>' + ''.join(NEW), 1)
# the three cards: counts from the lists
def card(line):
  b = re.search(r'Version line ' + re.escape(line) + r'</span>.*?</div></details>', v, re.S).group(0)
  n = b.count('<div class="ver">'); c = {k: b.count(f'data-kind="{k}"') for k in ('add', 'chg', 'del')}
  return f'<div class="lc"><b>{line}</b><span>{n} version{"s" if n != 1 else ""}</span><span class="k-add">＋{c["add"]} added</span><span class="k-chg">✎{c["chg"]} changed</span><span class="k-del">✕{c["del"]} removed</span></div>'
v = re.sub(r'<div class="lcs">.*?</div></div>', '<div class="lcs">' + card('v1.0.x') + card('v1.9.x') + card('v1.8.x') + '</div>', v, count=1, flags=re.S)
S = S[:T.start()] + v + S[T.end():]
open('/home/claude/help/new.html', 'w').write(S)
print('versions ok', len(S), re.findall(r'<div class="lc"><b>(.*?)</b><span>(.*?)</span>', v))
