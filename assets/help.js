var HL=window.HL||{}; function T(s){ return HL[s]||s; }

(function(){
  var tabs=[].slice.call(document.querySelectorAll('.tab')), btns=[].slice.call(document.querySelectorAll('.tb')), res=document.getElementById('res'), q=document.getElementById('q');
  document.querySelectorAll('img[data-missing]').forEach(function(i){var f=i.closest('figure');if(f)f.remove();});
  function show(t, sec){
    if(!document.getElementById('tab-'+t)) t='start';
    tabs.forEach(function(x){x.hidden = x.dataset.tab!==t;});
    btns.forEach(function(b){b.setAttribute('aria-selected', b.dataset.go===t);});
    res.hidden=true;
    var cur=document.querySelector('.tb[aria-selected="true"]'); if(cur) cur.scrollIntoView({block:'nearest',inline:'nearest'});
    if(sec){var d=document.getElementById(t+'--'+sec); if(d){d.open=true; d.classList.add('hit'); setTimeout(function(){d.classList.remove('hit');},1600); d.scrollIntoView({block:'start'}); return;}}
    window.scrollTo(0,0);
  }
  function go(t, sec){ if(location.hash!=='#'+t){ try{history.pushState(null,'','#'+t);}catch(e){location.hash=t;} } show(t, sec); }
  document.addEventListener('click', function(e){
    var g=e.target.closest('[data-go]'); if(g){e.preventDefault(); go(g.dataset.go); return;}
    var a=e.target.closest('a[data-sec]'); if(a){e.preventDefault(); go(a.getAttribute('href').slice(1), a.dataset.sec); return;}
    var x=e.target.closest('.exp button'); if(x){x.closest('.tab').querySelectorAll('details.sec').forEach(function(d){d.open=x.dataset.x==='1';}); return;}
    var pf=e.target.closest('.pdf'); if(pf && pf.getAttribute('href')==='#') e.preventDefault();
  });
  document.querySelector('.tabs').addEventListener('keydown', function(e){
    var i=btns.indexOf(document.activeElement); if(i<0) return;
    var j = e.key==='ArrowRight'?i+1 : e.key==='ArrowLeft'?i-1 : e.key==='Home'?0 : e.key==='End'?btns.length-1 : -2;
    if(j===-2) return; e.preventDefault(); j=(j+btns.length)%btns.length; btns[j].focus(); go(btns[j].dataset.go);
  });
  function route(){ var h=decodeURIComponent(location.hash.slice(1)||'start').split('--'); show(h[0], h[1]); }
  window.addEventListener('hashchange', route);
  window.addEventListener('popstate', route);
  // r5: search in your own words: each word also finds the words the help uses for it (whole words)
  var SYN={"remove": ["delete"], "erase": ["delete"], "trash": ["delete"], "discard": ["delete", "cancel"], "bin": ["delete"], "autofill": ["fill"], "auto-fill": ["fill"], "populate": ["fill"], "paste": ["paste", "fill"], "password": ["password", "pin", "lock"], "passcode": ["pin"], "pin": ["pin", "password"], "unlock": ["unlock", "lock"], "secure": ["lock", "encrypt"], "encryption": ["encrypt"], "capture": ["record", "save"], "macro": ["record"], "recorder": ["record"], "record": ["record"], "multipage": ["several pages", "page 2"], "multi-page": ["several pages", "page 2"], "wizard": ["several pages", "next step"], "chain": ["several pages", "next step"], "steps": ["step"], "backup": ["backup", "export"], "restore": ["import", "backup"], "migrate": ["new computer", "backup"], "transfer": ["new computer", "backup"], "shortcut": ["shortcut", "alt + shift"], "hotkey": ["shortcut", "alt + shift"], "keyboard": ["shortcut", "ctrl"], "settings": ["settings"], "preferences": ["settings"], "options": ["options", "settings"], "theme": ["theme", "dark"], "dark": ["dark", "theme"], "night": ["dark", "theme"], "submit": ["submit", "send"], "send": ["send", "submit"], "button": ["click"], "click": ["click"], "premium": ["pro"], "paid": ["pro", "subscription"], "subscribe": ["subscription", "pro"], "price": ["subscription", "pro"], "free": ["free", "pro"], "toolbar": ["toolbar", "pin"], "icon": ["icon", "toolbar"], "badge": ["icon", "pin"], "undo": ["undo"], "revert": ["undo"], "rename": ["rename"], "move": ["move", "drag"], "copy": ["copy", "duplicate"], "privacy": ["privacy", "stored"], "data": ["stored", "privacy"], "tracking": ["tracking", "privacy"], "error": ["not found", "problem", "troubleshooting"], "problem": ["troubleshooting", "problem"], "broken": ["troubleshooting"], "stuck": ["troubleshooting", "paused"], "help": ["help"]};
  function alts(w){ return [w]; }
  // results with the word in their title first, then the ones that use it most
  function rank(words, hits){ return hits.map(function(x,i){ var s=0, t=norm(x.title);
    words.forEach(function(w){ [w].concat(syns(w)).forEach(function(a,j){ if(hasWord(t,a)) s+=j?6:12; s+=Math.min(x.text.split(a).length-1, 6)*(j?0.5:1); }); });
    return {x:x, s:s, i:i}; }).sort(function(a,b){ return b.s-a.s || a.i-b.i; }).map(function(o){ return o.x; }); }
  function syns(w){ return (SYN[w]||[]).filter(function(s){ return s!==w; }); }
  function hasWord(text, s){ return new RegExp('(^|[^a-z0-9])'+s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'s?([^a-z0-9]|$)').test(text); }
  // Search across every tab: lists matching sections; click one to open it
  function norm(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
  var idx=[]; document.querySelectorAll('.tab').forEach(function(t){
    var name=btns.filter(function(b){return b.dataset.go===t.dataset.tab;})[0].textContent;
    t.querySelectorAll('details.sec').forEach(function(d){ var id=d.id.split('--')[1]||''; idx.push({t:t.dataset.tab, sec:id, d:d, name:name, title:d.querySelector('.st').textContent, text:norm(d.textContent)}); });
  });
  q.addEventListener('input', function(){
    var words=norm(q.value).split(/\s+/).filter(Boolean);
    if(!words.length){ res.hidden=true; return; }
    var hits=rank(words, idx.filter(function(x){return words.every(function(w){return x.text.indexOf(w)>-1 || syns(w).some(function(a){return hasWord(x.text,a);});});}));
    res.innerHTML='<p class="kicker">'+hits.length+(hits.length===1?T(' result'):T(' results'))+'</p>'+hits.map(function(h,i){return '<a href="#'+h.t+'" data-hit="'+i+'"><b>'+h.title+'</b><br><small>'+h.name+'</small></a>';}).join('');
    res.hidden=false; res._hits=hits;
  });
  // r3: the search words stay highlighted in the section you open: “3 matches · ↑ ↓ · ✕”; cleared by a new search, another tab or Esc
  var marks=[], mi=0;
  function clearMarks(){ marks.forEach(function(m){ var p=m.parentNode; if(!p) return; p.replaceChild(document.createTextNode(m.textContent), m); p.normalize(); });
    marks=[]; var b=document.getElementById('qbar'); if(b) b.remove(); }
  function esc(s){ return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'); }
  function markIn(d, words, extra){
    clearMarks(); var re=new RegExp('('+words.map(esc).concat((extra||[]).map(function(s){ return '\\b'+esc(s)+'s?\\b'; })).join('|')+')','gi'), body=d.querySelector('.sb')||d, nodes=[];
    var w=document.createTreeWalker(d, NodeFilter.SHOW_TEXT, { acceptNode: function(n){ var p=n.parentElement;
      return !n.data.trim() || !p || p.closest('kbd,script,style,figure,.qbar,mark') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
    for(var n; (n=w.nextNode());) nodes.push(n);
    nodes.forEach(function(n){ re.lastIndex=0; if(!re.test(n.data)) return; re.lastIndex=0; var f=document.createDocumentFragment(), last=0, m;
      while((m=re.exec(n.data))){ if(m.index>last) f.appendChild(document.createTextNode(n.data.slice(last,m.index)));
        var k=document.createElement('mark'); k.className='qh'; k.textContent=m[0]; f.appendChild(k); marks.push(k); last=m.index+m[0].length; }
      if(last<n.data.length) f.appendChild(document.createTextNode(n.data.slice(last))); n.parentNode.replaceChild(f, n); });
    if(!marks.length) return;
    var bar=document.createElement('div'); bar.id='qbar'; bar.className='qbar'; bar.setAttribute('role','status');
    bar.innerHTML='<button type="button" class="back" data-q="back" title="'+T('Back to the search results')+'">← '+T('Back to results')+' ('+(res._hits?res._hits.length:0)+')</button><span><b>'+marks.length+'</b>'+(marks.length===1?T(' match'):T(' matches'))+T(' for “')+words.join(' ').replace(/[<>&]/g,'')+'”</span>'+
      '<button type="button" data-q="-1" title="'+T('Previous match')+'" aria-label="'+T('Previous match')+'">↑</button><button type="button" data-q="1" title="'+T('Next match')+'" aria-label="'+T('Next match')+'">↓</button><button type="button" data-q="0" title="'+T('Clear the highlights (Esc)')+'" aria-label="'+T('Clear the highlights')+'">✕</button>';
    body.insertBefore(bar, body.firstChild); mi=0; step(0);
  }
  function step(dir){ if(!marks.length) return; marks[mi].classList.remove('cur'); mi=(mi+dir+marks.length)%marks.length; marks[mi].classList.add('cur');
    marks[mi].scrollIntoView({block:'center'}); }
  document.addEventListener('click', function(e){ var b=e.target.closest('.qbar button'); if(!b) return; if(b.dataset.q==='back') return backToResults(); var v=+b.dataset.q; if(v) step(v); else clearMarks(); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape' && marks.length && document.activeElement!==q){ clearMarks(); } });
  q.addEventListener('input', clearMarks);
  var seen={}, lastHit=-1;
  q.addEventListener('input', function(){ if(res.hidden||!res._hits) return; res.querySelectorAll('a[data-hit]').forEach(function(a){ var h=res._hits[+a.dataset.hit]; if(seen[h.d.id]) a.classList.add('seen'); }); });
  function backToResults(){ if(!q.value.trim()) return; q.dispatchEvent(new Event('input')); window.scrollTo(0,0);
    var a=lastHit>-1 && res.querySelector('a[data-hit="'+lastHit+'"]'); if(a){ a.focus({preventScroll:true}); a.scrollIntoView({block:'nearest'}); } }
  q.addEventListener('focus', function(){ if(q.value.trim() && res.hidden) backToResults(); });
  q.addEventListener('click', function(){ if(q.value.trim() && res.hidden) backToResults(); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape' && !res.hidden){ e.preventDefault(); e.stopImmediatePropagation(); res.hidden=true; } }, true);
  btns.forEach(function(b){ b.addEventListener('click', clearMarks); });
  res.addEventListener('click', function(e){ var a=e.target.closest('a[data-hit]'); if(!a) return; e.preventDefault(); var h=res._hits[+a.dataset.hit], words=norm(q.value).split(/\s+/).filter(Boolean); seen[h.d.id]=1; lastHit=+a.dataset.hit; q.blur();
    if(h.sec) go(h.t,h.sec); else { go(h.t); h.d.open=true; h.d.scrollIntoView({block:'start'}); }
    markIn(h.d, words, [].concat.apply([], words.map(syns))); });
  // Version filters
  var fk='all', ft='all';
  document.querySelectorAll('.filters .chip').forEach(function(c){ c.addEventListener('click', function(){
    if(c.dataset.f){ fk=c.dataset.f; document.querySelectorAll('.chip[data-f]').forEach(function(x){x.classList.toggle('on',x===c);}); }
    else { ft=c.dataset.t; document.querySelectorAll('.chip[data-t]').forEach(function(x){x.classList.toggle('on',x===c);}); }
    document.querySelectorAll('ul.chg li').forEach(function(li){ li.hidden = (fk!=='all'&&li.dataset.kind!==fk)||(ft!=='all'&&li.dataset.tier!==ft); });
    document.querySelectorAll('table.ft tr[data-tier]').forEach(function(tr){ tr.hidden = ft!=='all'&&tr.dataset.tier!==ft; });
    document.querySelectorAll('.ver').forEach(function(v){ v.hidden = !v.querySelector('li:not([hidden])'); });
  }); });
  // r5: the theme, remembered on this device
  function theme(v){ if(v==='light'||v==='dark') document.documentElement.setAttribute('data-theme', v); else document.documentElement.removeAttribute('data-theme');
    document.querySelectorAll('.theme button').forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.th===(v||'auto'))); }); }
  var th='auto'; try{ th=localStorage.getItem('bon-help-theme')||'auto'; }catch(e){} theme(th);
  document.querySelectorAll('.theme button').forEach(function(b){ b.addEventListener('click', function(){ theme(b.dataset.th); try{ localStorage.setItem('bon-help-theme', b.dataset.th); }catch(e){} }); });
  // r5: 🔗 on each topic copies a link that opens it
  function toast(m){ var t=document.createElement('div'); t.className='toast'; t.setAttribute('role','status'); t.textContent=m; document.body.appendChild(t); setTimeout(function(){ t.remove(); }, 2200); }
  document.querySelectorAll('details.sec[id]').forEach(function(d){ var s=d.querySelector('summary'); if(!s||!d.querySelector('.sb')||d.querySelector('.tlink')) return;
    var b=document.createElement('button'); b.type='button'; b.className='tlink'; b.textContent=T('🔗 Link'); b.title=T('Copy a link to this topic'); b.setAttribute('aria-label',T('Copy a link to the topic “')+s.textContent.trim()+'”');
    b.addEventListener('click', function(e){ e.preventDefault(); e.stopPropagation(); var u=location.href.split('#')[0]+'#'+d.id;
      var done=function(){ toast(T('Link copied')); }; try{ navigator.clipboard.writeText(u).then(done, function(){ prompt(T('Copy this link:'), u); }); }catch(x){ prompt(T('Copy this link:'), u); } });
    var w=document.createElement('div'); w.className='tlw'; w.appendChild(b); var sb=d.querySelector('.sb'); sb.insertBefore(w, sb.firstChild); });
  route();
})();

(function(){ var sel=document.getElementById('lang'); if(!sel) return;
  sel.addEventListener('change', function(){ var l=sel.value; try{ localStorage.setItem('bon-help-lang', l); }catch(x){}
    var page=(location.pathname.split('/').pop()||'index.html'); location.href='../'+l+'/'+page+location.hash; }); })();
