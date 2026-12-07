# Help 1.0.1 r3: the search words are highlighted inside the opened section, with “3 matches · ↑ ↓ · ✕”.
S = open('/home/claude/help/new2.html').read()
def one(a, b):
    global S
    assert S.count(a) == 1, (a[:70], S.count(a)); S = S.replace(a, b)
one('</style>', '''mark.qh{background:color-mix(in srgb,#ffd60a 55%,transparent);color:inherit;border-radius:3px;padding:0 1px}
mark.qh.cur{background:#ffd60a;color:#1d1d1f;box-shadow:0 0 0 2px #ff9f0a}
.qbar{position:sticky;top:112px;z-index:3;display:flex;align-items:center;gap:6px;margin:0 0 10px;padding:6px 8px 6px 12px;width:max-content;max-width:100%;
  font-size:13px;background:var(--card);border:1px solid var(--line);border-radius:999px;box-shadow:0 2px 10px rgba(0,0,0,.08)}
.qbar span{color:var(--sub);margin-right:4px}.qbar span b{color:var(--ink)}
.qbar button{font:inherit;font-size:13px;color:var(--ink);background:var(--soft);border:1px solid var(--line);border-radius:999px;min-width:30px;padding:2px 9px;cursor:pointer}
.qbar button:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
@media (max-width:820px){.qbar{top:8px}}
@media print{mark.qh,mark.qh.cur{background:none;box-shadow:none}.qbar{display:none}}
</style>''')
one('''  res.addEventListener('click', function(e){ var a=e.target.closest('a[data-hit]'); if(!a) return; e.preventDefault(); var h=res._hits[+a.dataset.hit]; q.value=''; if(h.sec) go(h.t,h.sec); else { go(h.t); h.d.open=true; h.d.scrollIntoView({block:'start'}); } });''',
'''  // r3: the search words stay highlighted in the section you open: “3 matches · ↑ ↓ · ✕”; cleared by a new search, another tab or Esc
  var marks=[], mi=0;
  function clearMarks(){ marks.forEach(function(m){ var p=m.parentNode; if(!p) return; p.replaceChild(document.createTextNode(m.textContent), m); p.normalize(); });
    marks=[]; var b=document.getElementById('qbar'); if(b) b.remove(); }
  function esc(s){ return s.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&'); }
  function markIn(d, words){
    clearMarks(); var re=new RegExp('('+words.map(esc).join('|')+')','gi'), body=d.querySelector('.sb')||d, nodes=[];
    var w=document.createTreeWalker(d, NodeFilter.SHOW_TEXT, { acceptNode: function(n){ var p=n.parentElement;
      return !n.data.trim() || !p || p.closest('kbd,script,style,figure,.qbar,mark') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
    for(var n; (n=w.nextNode());) nodes.push(n);
    nodes.forEach(function(n){ re.lastIndex=0; if(!re.test(n.data)) return; re.lastIndex=0; var f=document.createDocumentFragment(), last=0, m;
      while((m=re.exec(n.data))){ if(m.index>last) f.appendChild(document.createTextNode(n.data.slice(last,m.index)));
        var k=document.createElement('mark'); k.className='qh'; k.textContent=m[0]; f.appendChild(k); marks.push(k); last=m.index+m[0].length; }
      if(last<n.data.length) f.appendChild(document.createTextNode(n.data.slice(last))); n.parentNode.replaceChild(f, n); });
    if(!marks.length) return;
    var bar=document.createElement('div'); bar.id='qbar'; bar.className='qbar'; bar.setAttribute('role','status');
    bar.innerHTML='<span><b>'+marks.length+'</b> match'+(marks.length===1?'':'es')+' for “'+words.join(' ').replace(/[<>&]/g,'')+'”</span>'+
      '<button type="button" data-q="-1" title="Previous match" aria-label="Previous match">↑</button><button type="button" data-q="1" title="Next match" aria-label="Next match">↓</button><button type="button" data-q="0" title="Clear the highlights (Esc)" aria-label="Clear the highlights">✕</button>';
    body.insertBefore(bar, body.firstChild); mi=0; step(0);
  }
  function step(dir){ if(!marks.length) return; marks[mi].classList.remove('cur'); mi=(mi+dir+marks.length)%marks.length; marks[mi].classList.add('cur');
    marks[mi].scrollIntoView({block:'center'}); }
  document.addEventListener('click', function(e){ var b=e.target.closest('.qbar button'); if(!b) return; var v=+b.dataset.q; if(v) step(v); else clearMarks(); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape' && marks.length && document.activeElement!==q){ clearMarks(); } });
  q.addEventListener('input', clearMarks);
  btns.forEach(function(b){ b.addEventListener('click', clearMarks); });
  res.addEventListener('click', function(e){ var a=e.target.closest('a[data-hit]'); if(!a) return; e.preventDefault(); var h=res._hits[+a.dataset.hit], words=norm(q.value).split(/\\s+/).filter(Boolean); q.value='';
    if(h.sec) go(h.t,h.sec); else { go(h.t); h.d.open=true; h.d.scrollIntoView({block:'start'}); }
    markIn(h.d, words); });''')
one('<span class="vchip">Help <b>v1.0.1 r2</b></span>', '<span class="vchip">Help <b>v1.0.1 r3</b></span>')
open('/home/claude/help/new3.html', 'w').write(S); print('ok')
