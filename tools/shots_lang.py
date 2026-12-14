# Help screenshots for 1.0.1 in another language: the same Demo profile and steps as shots2.py, with the extension switched to LANG
# (python3 shots_lang.py hi → shots_hi/). Button labels come from the extension's own i18n/<lang>.json.
# Demo › Government (Income Tax login ⭐, EPFO passbook ⭐, Passport Seva), Travel (Train booking), Online application (4 pages).
import os, sys, json
sys.path.insert(0, '/home/claude/repo/tests')
from flowkit import Kit, sync_playwright
LANG = sys.argv[1]; sys.argv = sys.argv[:1]
OUT = f'/home/claude/help/shots_{LANG}'; os.makedirs(OUT, exist_ok=True)
DICT = json.load(open(f'/home/claude/repo/BonAutoFillPage/i18n/{LANG}.json'))
def tr(s): return DICT.get(s, s)
def part(s, i=0): return tr(s).replace('▶', '').replace('✓', '').split('{}')[i].strip()
B = 'http://apply.example/flow/'; D = 'http://{}.example/'; W, H = 1280, 860
ONLY = set(sys.argv[1:])
def want(n): return not ONLY or n in ONLY
def size(pg, w=W, h=H): pg.set_viewport_size({'width': w, 'height': h})
CSS = "body{margin:0;font:15px/1.6 system-ui,sans-serif;background:#eef2f6;color:#1f2933;padding:28px 40px} body>*{max-width:640px;margin-left:auto!important;margin-right:auto!important} h1{font-size:24px;background:#1f4e79;color:#fff;margin:-28px -40px 24px!important;max-width:none!important;padding:14px 40px} form,main{background:#fff;border-radius:12px;padding:20px 32px;box-shadow:0 2px 10px #0001;display:block} input:not([type=checkbox]),select,textarea{font:inherit;padding:8px 10px;border:1px solid #cbd2d9;border-radius:6px;display:block;margin:4px 0 14px;width:320px} a,button{display:inline-block;background:#1f4e79;color:#fff!important;text-decoration:none;border:0;border-radius:6px;padding:9px 22px;margin:6px 6px 0 0}"
def nice(pg):
  try: pg.add_style_tag(content=CSS)
  except Exception: pass
def shot(pg, name, **kw): pg.wait_for_timeout(350); pg.screenshot(path=f'{OUT}/{name}.png', **kw); print('shot', name, flush=True)

RULES = '--host-resolver-rules=MAP apply.example 127.0.0.1:8000, MAP *.example 127.0.0.1:8010'
class _C:
  def __init__(s, c): s.c = c
  def launch_persistent_context(s, prof, **kw): kw['args'] = kw.get('args', []) + [RULES]; return s.c.launch_persistent_context(prof, **kw)
class _P:
  def __init__(s, p): s.chromium = _C(p.chromium)
with sync_playwright() as p0:
  p = _P(p0)
  k = Kit(p, '_helpshots_' + LANG); mg = k.mg
  k.L(f"const t=await L.load('{k.pid}');L.find(t,'fa')[0].name='Online application';t.children.unshift({{id:'fg',type:'folder',name:'Government',children:[]}},{{id:'ft',type:'folder',name:'Travel',children:[]}});await L.store('{k.pid}',t);return 1")
  k.L(f"await L.patch('{k.pid}',{{name:'Demo'}});return 1")
  k.L(f"const s=(await chrome.storage.local.get('settings')).settings||{{}};await chrome.storage.local.set({{settings:{{...s,lang:'{LANG}'}}}});return 1"); mg.reload(); mg.wait_for_timeout(1500)
  # one-page saves, recorded the real way (⏺ Record → New page in the chosen folder → type → Done)
  def rec1(url, fid, typing):
    k.L(f"await L.setPlace('{k.pid}','{fid}');return 1")
    pg = k.ctx.new_page(); size(pg); pg.goto(url); pg.wait_for_timeout(400); rw = k.recwin(pg, part('New page in…').rstrip('…')); k.start(rw, pg)
    for sel, txt in typing: pg.click(sel); pg.keyboard.type(txt)
    k.press(pg, tr('Done'), wait=2500); pg.close()
  rec1(D.format('incometax') + 'itax.html', 'fg', [('#pan', 'ABCDE1234F'), ('#password', 'demo-pass')])
  rec1(D.format('epfo') + 'epfo.html', 'fg', [('#uan', '100200300400'), ('#pwd', 'demo-pass')])
  rec1(D.format('passportseva') + 'passport.html', 'fg', [('#login', 'asha.demo')])
  rec1(D.format('trains') + 'train.html', 'ft', [('#from', 'Kolkata'), ('#to', 'Bengaluru')])
  k.L(f"await L.setPlace('{k.pid}','fa');return 1")
  # names as people would keep them; two favourites
  names = {'itax': 'Income Tax login', 'epfo': 'EPFO passbook', 'passport': 'Passport Seva', 'train': 'Train booking'}
  k.L(f"const t=await L.load('{k.pid}');const N={json.dumps(names)};for(const f of [L.find(t,'fg')[0],L.find(t,'ft')[0]])for(const c of f.children){{const key=Object.keys(N).find(x=>(c.url||'').includes(x+'.html'));if(key)c.name=N[key];if(key==='itax'||key==='epfo')c.fav=true}}await L.store('{k.pid}',t);return 1")
  # the 4-page Online application, with Submit (gets 🔒)
  pg = k.ctx.new_page(); size(pg); pg.goto(B + '1.html'); pg.wait_for_timeout(300); rw = k.recwin(pg, part('New page in…').rstrip('…')); k.start(rw, pg)
  pg.click('[name=fullname]'); pg.keyboard.type('Asha Demo'); pg.click('#cont1'); pg.wait_for_load_state(); pg.wait_for_timeout(1500)
  pg.click('[name=email]'); pg.keyboard.type('asha@example.com'); pg.click('[name=phone]'); pg.keyboard.type('9876543210')
  pg.focus('#state'); pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(200); pg.focus('#city'); pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(400)
  nice(pg); shot(pg, 'record-bar')
  pg.click('#more'); pg.wait_for_timeout(300); pg.click('[name=altphone]'); pg.keyboard.type('9800000000')
  pg.click('#cont2'); pg.wait_for_url('**/3.html', timeout=8000); pg.wait_for_timeout(1500)
  pg.click('[name=street]'); pg.keyboard.type('12 Park Street'); pg.click('[name=pin]'); pg.keyboard.type('560001')
  with k.ctx.expect_page() as np: pg.click('#review')
  p4 = np.value; size(p4); p4.wait_for_load_state(); p4.wait_for_timeout(1800)
  p4.click('#agree'); p4.click('[name=remarks]'); p4.keyboard.type('All correct'); p4.wait_for_timeout(300)
  p4.click('#submit'); p4.wait_for_timeout(1500)
  pr = [t for t in k.ctx.pages if t.url.startswith(B)][-1]; size(pr); nice(pr); k.press(pr, tr('Steps'), wait=800); shot(pr, 'record-steps'); k.press(pr, tr('Done'), wait=3500)
  [t.close() for t in k.ctx.pages if t.url.startswith(B)]
  pages = k.census(); print([(x['name'], len(x['fields'])) for x in pages])
  tree = k.L(f"const t=await L.load('{k.pid}');const w=n=>({{n:n.name,f:n.fav||false,c:(n.children||[]).map(w)}});return w(t)"); print(json.dumps(tree))

  # Manager
  size(mg); mg.reload(); mg.wait_for_timeout(1500); k.esc(); mg.mouse.move(1200, 840); shot(mg, 'manager')
  mg.locator('.node', has_text='Online application').first.click(); mg.wait_for_timeout(500)
  mg.locator('.node', has_text=pages[3]['name']).last.click(); mg.wait_for_timeout(900); mg.mouse.move(1200, 840); shot(mg, 'saved-page')
  mg.locator('.node', has_text=pages[1]['name']).last.click(); mg.wait_for_timeout(700)
  try: mg.locator('button', has_text=tr('Add')).first.click(); mg.wait_for_timeout(600); shot(mg, 'add-menu'); mg.keyboard.press('Escape')
  except Exception as e: print('add menu', e)
  try: mg.click('#cfg'); mg.wait_for_timeout(600); shot(mg, 'settings-menu'); mg.keyboard.press('Escape'); mg.wait_for_timeout(300)
  except Exception as e: print('cfg', e)
  try: mg.locator('.sfoot .sfb').first.click(); mg.wait_for_timeout(700); shot(mg, 'new-profile'); mg.keyboard.press('Escape'); mg.wait_for_timeout(300)
  except Exception as e: print('newprof', e)
  try:
    mg.locator('button', has_text=tr('Help')).first.click(); mg.wait_for_timeout(400); mg.get_by_text(tr('Getting started · {} of {}').split('·')[0].strip()).first.click(); mg.wait_for_timeout(900)
    shot(mg, 'getting-started'); mg.keyboard.press('Escape'); mg.wait_for_timeout(300)
  except Exception as e: print('gs', e)

  # Pop-up (toolbar click) on the Income Tax page
  it = k.ctx.new_page(); size(it); it.goto(D.format('incometax') + 'itax.html'); it.wait_for_timeout(600); tid = k.tab(it)
  pp = k.ctx.new_page(); size(pp, 400, 600); pp.goto(f'chrome-extension://{k.eid}/popup.html?tab={tid}'); pp.wait_for_timeout(1200)
  bb = pp.evaluate("()=>{const r=document.body.getBoundingClientRect();return [Math.ceil(r.width),Math.ceil(Math.max(r.height,document.documentElement.scrollHeight))]}")
  print('popup body', bb); size(pp, 400, min(max(bb[1], 200), 900)); pp.wait_for_timeout(300); shot(pp, 'popup'); pp.close()

  # Save window (💾 Save this page) on the Income Tax page
  it.bring_to_front()
  ps = k.ctx.new_page(); size(ps); ps.goto(D.format('passportseva') + 'passport.html'); ps.wait_for_timeout(500); ps.click('#login'); ps.keyboard.type('asha.demo'); pt = k.tab(ps)
  k.sw.evaluate(f"async()=>{{const t=await chrome.tabs.get({pt});await self.T_menu({{menuItemId:'s|{k.pid}|fg'}},t)}}"); ps.wait_for_timeout(2500); shot(ps, 'save-dialog')

  # Fill the Online application: being filled, the 🔒 question, the page that tried to send, done
  pg = k.open_fill(pages[0]['id']); got = set()
  for _ in range(200):
    ts = [t for t in k.ctx.pages if t.url.startswith(B)]; pg = ts[-1] if ts else pg; size(pg); nice(pg)
    try: b = k.bar(pg, '#bpaf-bar')
    except Exception: b = ''
    CL = part('▶ Click it'); P2 = part('Page {} of {}') + ' 2'; FS = max(tr('✓ {} pages filled and sent').replace('✓', '').split('{}'), key=len).strip()
    if P2 in b and CL in b and 'fill' not in got: shot(pg, 'filling'); got.add('fill')
    if 'Submit' in b and CL in b and 'ask' not in got: shot(pg, 'asks-submit'); got.add('ask')
    if '⛔' in b and 'guard' not in got: shot(pg, 'page-tried-to-send'); got.add('guard')
    if FS in b:
      k.press(pg, tr('Steps'), '#bpaf-bar', 800); shot(pg, 'filled-and-sent'); got.add('done'); break
    if '⛔' in b: k.press(pg, tr('Send it'), '#bpaf-bar', 1200)
    elif CL in b: k.press(pg, CL, '#bpaf-bar', 1500)
    pg.wait_for_timeout(300)
  print('got', got, 'errs', k.errs)
  k.ctx.close()
