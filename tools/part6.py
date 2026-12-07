# Help 1.0.1 r5: theme switch, search in your own words, 🔗 link to a topic, glossary, troubleshooting checklist.
import re
S = open('/home/claude/help/new4.html').read()
def one(a, b):
    global S
    assert S.count(a) == 1, (a[:70], S.count(a)); S = S.replace(a, b)
def add_after(sid, new_id, title, body):
    global S
    m = re.search(r'<details class="sec" id="' + re.escape(sid) + r'".*?</div></details>', S, re.S); assert m, sid
    S = S[:m.end()] + f'\n<details class="sec" id="{new_id}"><summary><span class="st">{title}</span></summary><div class="sb">{body}</div></details>' + S[m.end():]
def table(rows, head):
    return '<div class="tw"><table class="keys grid"><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'

# ── styles
one('</style>', '''.theme{display:inline-flex;background:var(--soft);border:1px solid var(--line);border-radius:999px;padding:2px}
.theme button{font:inherit;font-size:14px;line-height:1;background:none;border:0;border-radius:999px;padding:5px 8px;cursor:pointer;color:var(--ink)}
.theme button[aria-pressed="true"]{background:var(--card);box-shadow:0 1px 3px rgba(0,0,0,.18)}
.theme button:focus-visible,.tlink:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.tlw{float:right;margin:2px 0 4px 12px}.tlink{font:inherit;font-size:13px;font-weight:500;color:var(--sub);background:var(--soft);border:1px solid var(--line);border-radius:999px;padding:2px 10px;cursor:pointer}.tlink:hover{color:var(--ink)}
.note a{color:color-mix(in srgb,var(--accent) 70%,var(--ink))}
.badge.a{color:var(--ink)!important;background:color-mix(in srgb,#30b0c7 26%,transparent)!important}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#1d1d1f;color:#fff;font-size:14px;padding:8px 16px;border-radius:999px;box-shadow:0 6px 20px rgba(0,0,0,.25);z-index:9}
.res .syn{font-size:13px;color:var(--sub);margin:-4px 0 8px}
@media print{.theme,.tlink,.toast{display:none!important}}
</style>''')

# ── 1 theme switch in the top bar (remembered on this device)
one('<div class="tools">\n', '''<div class="tools">
    <div class="theme" role="group" aria-label="Theme"><button type="button" data-th="light" title="Light" aria-label="Light theme">☀️</button><button type="button" data-th="dark" title="Dark" aria-label="Dark theme">🌙</button><button type="button" data-th="auto" title="Auto: follow your computer" aria-label="Automatic theme, follows your computer">🌓</button></div>
''')

# ── 2 search in your own words · 3 links to a topic · the routes
SYN = {
 'remove': ['delete'], 'erase': ['delete'], 'trash': ['delete'], 'discard': ['delete', 'cancel'], 'bin': ['delete'],
 'autofill': ['fill'], 'auto-fill': ['fill'], 'populate': ['fill'], 'paste': ['paste', 'fill'],
 'password': ['password', 'pin', 'lock'], 'passcode': ['pin'], 'pin': ['pin', 'password'], 'unlock': ['unlock', 'lock'], 'secure': ['lock', 'encrypt'], 'encryption': ['encrypt'],
 'capture': ['record', 'save'], 'macro': ['record'], 'recorder': ['record'], 'record': ['record'],
 'multipage': ['several pages', 'page 2'], 'multi-page': ['several pages', 'page 2'], 'wizard': ['several pages', 'next step'], 'chain': ['several pages', 'next step'], 'steps': ['step'],
 'backup': ['backup', 'export'], 'restore': ['import', 'backup'], 'migrate': ['new computer', 'backup'], 'transfer': ['new computer', 'backup'],
 'shortcut': ['shortcut', 'alt + shift'], 'hotkey': ['shortcut', 'alt + shift'], 'keyboard': ['shortcut', 'ctrl'],
 'settings': ['settings'], 'preferences': ['settings'], 'options': ['options', 'settings'],
 'theme': ['theme', 'dark'], 'dark': ['dark', 'theme'], 'night': ['dark', 'theme'],
 'submit': ['submit', 'send'], 'send': ['send', 'submit'], 'button': ['click'], 'click': ['click'],
 'premium': ['pro'], 'paid': ['pro', 'subscription'], 'subscribe': ['subscription', 'pro'], 'price': ['subscription', 'pro'], 'free': ['free', 'pro'],
 'toolbar': ['toolbar', 'pin'], 'icon': ['icon', 'toolbar'], 'badge': ['icon', 'pin'],
 'undo': ['undo'], 'revert': ['undo'], 'rename': ['rename'], 'move': ['move', 'drag'], 'copy': ['copy', 'duplicate'],
 'privacy': ['privacy', 'stored'], 'data': ['stored', 'privacy'], 'tracking': ['tracking', 'privacy'],
 'error': ['not found', 'problem', 'troubleshooting'], 'problem': ['troubleshooting', 'problem'], 'broken': ['troubleshooting'], 'stuck': ['troubleshooting', 'paused'], 'help': ['help'],
}
import json
one("return words.every(function(w){return x.text.indexOf(w)>-1;});",
    "return words.every(function(w){return x.text.indexOf(w)>-1 || syns(w).some(function(a){return hasWord(x.text,a);});});")
JS_SYN = r"""
  function alts(w){ return [w]; }
  function syns(w){ return (SYN[w]||[]).filter(function(s){ return s!==w; }); }
  function hasWord(text, s){ return new RegExp('(^|[^a-z0-9])'+s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'s?([^a-z0-9]|$)').test(text); }
"""
one("  // Search across every tab: lists matching sections; click one to open it",
    "  // r5: search in your own words: each word also finds the words the help uses for it (whole words)\n  var SYN=" + json.dumps(SYN, ensure_ascii=False) + ";" + JS_SYN + "  // Search across every tab: lists matching sections; click one to open it")
# the highlights use the same words
one("markIn(h.d, words); });", "markIn(h.d, words, [].concat.apply([], words.map(syns))); });")
one("function markIn(d, words){\n    clearMarks(); var re=new RegExp('('+words.map(esc).join('|')+')','gi')", r"""function markIn(d, words, extra){
    clearMarks(); var re=new RegExp('('+words.map(esc).concat((extra||[]).map(function(s){ return '\\b'+esc(s)+'s?\\b'; })).join('|')+')','gi')""")
# the route: #tab or #tab--topic opens that topic
one("  window.addEventListener('hashchange', function(){ show(location.hash.slice(1)||'start'); });",
    "  function route(){ var h=decodeURIComponent(location.hash.slice(1)||'start').split('--'); show(h[0], h[1]); }\n  window.addEventListener('hashchange', route);")
one("  window.addEventListener('popstate', function(){ show(location.hash.slice(1)||'start'); });", "  window.addEventListener('popstate', route);")
one("  show(location.hash.slice(1)||'start');\n})();", r"""  // r5: the theme, remembered on this device
  function theme(v){ if(v==='light'||v==='dark') document.documentElement.setAttribute('data-theme', v); else document.documentElement.removeAttribute('data-theme');
    document.querySelectorAll('.theme button').forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.th===(v||'auto'))); }); }
  var th='auto'; try{ th=localStorage.getItem('bon-help-theme')||'auto'; }catch(e){} theme(th);
  document.querySelectorAll('.theme button').forEach(function(b){ b.addEventListener('click', function(){ theme(b.dataset.th); try{ localStorage.setItem('bon-help-theme', b.dataset.th); }catch(e){} }); });
  // r5: 🔗 on each topic copies a link that opens it
  function toast(m){ var t=document.createElement('div'); t.className='toast'; t.setAttribute('role','status'); t.textContent=m; document.body.appendChild(t); setTimeout(function(){ t.remove(); }, 2200); }
  document.querySelectorAll('details.sec[id]').forEach(function(d){ var s=d.querySelector('summary'); if(!s||!d.querySelector('.sb')||d.querySelector('.tlink')) return;
    var b=document.createElement('button'); b.type='button'; b.className='tlink'; b.textContent='🔗 Link'; b.title='Copy a link to this topic'; b.setAttribute('aria-label','Copy a link to the topic “'+s.textContent.trim()+'”');
    b.addEventListener('click', function(e){ e.preventDefault(); e.stopPropagation(); var u=location.href.split('#')[0]+'#'+d.id;
      var done=function(){ toast('Link copied'); }; try{ navigator.clipboard.writeText(u).then(done, function(){ prompt('Copy this link:', u); }); }catch(x){ prompt('Copy this link:', u); } });
    var w=document.createElement('div'); w.className='tlw'; w.appendChild(b); var sb=d.querySelector('.sb'); sb.insertBefore(w, sb.firstChild); });
  route();
})();""")

# ── 4 glossary (Getting started)
add_after('start--clicks', 'start--words', 'Words used in BonAutoFillPage', table([
 ['<b>Profile</b>', 'A locked tree of your saved pages for one person or one kind of work (Personal, Work…). Each profile has its own password and PIN.'],
 ['<b>Folder</b>', 'A place to group pages inside a profile, like a bookmark folder.'],
 ['<b>Page</b>', 'One saved web form: its address and its steps.'],
 ['<b>Step</b>', 'One row of a page: a box to fill (📝) or a click (👆). Steps run from top to bottom.'],
 ['<b>Ask / Auto</b>', 'The switch on a click step: <b>Ask</b> waits for your ▶ before clicking; <b>Auto</b> clicks by itself.'],
 ['<b>🔒 Protected</b>', 'A click (usually Submit) locked to Ask. Making it Auto, or removing the lock, needs your password or PIN.'],
 ['<b>Form over several pages</b>', 'Pages linked in order (Step 1 → Step 2 → …); one Open &amp; fill runs them all. Also called a chain.'],
 ['<b>Fill bar / record bar</b>', 'The small dark bar at the bottom of the web page while BonAutoFillPage fills or records.'],
 ['<b>Submit guard</b>', 'While filling, the page can’t send its form unless you approved that click.'],
 ['<b>My details · Info card</b>', 'Cards for details you type once (name, address; passport, company number) and use on many forms.'],
 ['<b>Basic · 💎 Pro</b>', 'How much the Manager shows. Pro adds recording across pages, page options and more; it is free for a limited time.'],
 ['<b>Manager · Launchpad</b>', 'The Manager is the full window with your tree; the Launchpad is its start page with your ☆ favourites.'],
], ['Word', 'What it means']))

# ── 6 troubleshooting (Questions & help, first)
m = re.search(r'<details class="sec" id="faq--not-filled"', S)
S = S[:m.start()] + '<details class="sec" id="faq--troubleshooting" open><summary><span class="st">Troubleshooting checklist</span></summary><div class="sb"><p>Find what you see in the first column. Most problems take one step to fix.</p>' + table([
 ['The menu or icon does nothing on a page', 'Extensions can’t work on some pages (Chrome Web Store, <code>chrome://</code>, the PDF viewer).', 'Open the form in a normal web tab.'],
 ['🔒 Unlock first / locked', 'The profile locked itself (auto-lock, sleep, Lock all).', 'Click the toolbar icon or the profile, and enter your password or PIN.'],
 ['Some boxes weren’t filled', 'The site changed its form, a notice covered it, or the box checks as you type.', 'See ☰ Steps for ⚠️; fill the box yourself and click 🔄 Update saved entry; or turn on Type slowly (Options).'],
 ['It stopped and asks “Next: ⚠️ Submit”', 'Final and 🔒 clicks always wait for you, by design.', 'Check the page, then ▶ Click it. To let a click run by itself, switch it to Auto (💎 Pro for a final click).'],
 ['“⚠️ The page changed” or “This isn’t …”', 'The page was reloaded or replaced while filling.', '▶ Fill here to fill it again, or ✕ Stop.'],
 ['“⛔ The page tried to send the form”', 'The site tried to send the form by itself (Enter, or a script).', 'Send it if that’s what you want; otherwise Don’t send.'],
 ['The bar disappeared', 'You moved it, closed the tab, or the fill ended.', 'Double-click the grip ⠿ to put it back; start the fill again from the toolbar icon.'],
 ['Recording stopped at page 2 (Basic)', 'Basic records one page.', '✓ Done saves page 1. Switch to 💎 Pro (free for now) to record every page.'],
 ['The save dialog didn’t open', 'The page doesn’t allow it, or the profile is locked.', 'Unlock from the toolbar icon; on special pages a small window opens instead.'],
 ['Forgot the password or PIN', 'They are never stored anywhere we can see.', 'On the unlock screen, use your 🧩 recovery key or your recovery question, then choose a new password. Without them the profile can’t be opened.'],
 ['Something else', '—', 'See Contact below; describe the page and what you expected. Never send passwords or backups.'],
], ['What you see', 'Why', 'What to do']) + '</div></details>\n' + S[m.start():]

one('<div class="wrap" id="main">', '<div class="wrap" id="main" role="main">')
one('<aside class="promo" role="note" aria-label="💎 Pro is free for now">', '<aside class="promo" aria-label="💎 Pro is free for now">')
one('<nav class="tabs" role="tablist" aria-label="Help topics">', '<nav class="tabs" aria-label="Help topics"><div role="tablist" aria-label="Help topics" style="display:contents">')
one('</nav>\n<aside class="promo"', '</div></nav>\n<aside class="promo"')
one('<h3>Real clicks, the Chrome way</h3>', '<p><b>Real clicks, the Chrome way.</b></p>')
one('<span class="vchip">Help <b>v1.0.1 r4</b></span>', '<span class="vchip">Help <b>v1.0.1 r5</b></span>')
one("var hits=idx.filter(", "var hits=rank(words, idx.filter(")
S = S.replace("return x.text.indexOf(w)>-1 || syns(w).some(function(a){return hasWord(x.text,a);});});});", "return x.text.indexOf(w)>-1 || syns(w).some(function(a){return hasWord(x.text,a);});});}));", 1)
one("  function alts(w){ return [w]; }", r"""  function alts(w){ return [w]; }
  // results with the word in their title first, then the ones that use it most
  function rank(words, hits){ return hits.map(function(x,i){ var s=0, t=norm(x.title);
    words.forEach(function(w){ [w].concat(syns(w)).forEach(function(a,j){ if(hasWord(t,a)) s+=j?6:12; s+=Math.min(x.text.split(a).length-1, 6)*(j?0.5:1); }); });
    return {x:x, s:s, i:i}; }).sort(function(a,b){ return b.s-a.s || a.i-b.i; }).map(function(o){ return o.x; }); }""")
open('/home/claude/help/new5.html', 'w').write(S); print('ok')
