# Help 1.0.1 r4: the search stays: words kept in the box, “← Back to results (N)”, the list again from the box, visited results ✓.
S = open('/home/claude/help/new3.html').read()
def one(a, b):
    global S
    assert S.count(a) == 1, (a[:70], S.count(a)); S = S.replace(a, b)
one('</style>', '''.res a.seen{opacity:.72}.res a.seen b::after{content:"  ✓ opened";font-size:12px;font-weight:600;color:var(--ok)}
.qbar button.back{min-width:0;padding:2px 12px;font-weight:600;margin-right:4px}
</style>''')
# the result list remembers which results you opened
one("""  q.addEventListener('input', clearMarks);""",
"""  q.addEventListener('input', clearMarks);
  var seen={}, lastHit=-1;
  q.addEventListener('input', function(){ if(res.hidden||!res._hits) return; res.querySelectorAll('a[data-hit]').forEach(function(a){ var h=res._hits[+a.dataset.hit]; if(seen[h.d.id]) a.classList.add('seen'); }); });
  function backToResults(){ if(!q.value.trim()) return; q.dispatchEvent(new Event('input')); window.scrollTo(0,0);
    var a=lastHit>-1 && res.querySelector('a[data-hit="'+lastHit+'"]'); if(a){ a.focus({preventScroll:true}); a.scrollIntoView({block:'nearest'}); } }
  q.addEventListener('focus', function(){ if(q.value.trim() && res.hidden) backToResults(); });
  q.addEventListener('click', function(){ if(q.value.trim() && res.hidden) backToResults(); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape' && !res.hidden){ e.preventDefault(); e.stopImmediatePropagation(); res.hidden=true; } }, true);""")
# opening a result keeps the words in the box; the match bar offers the way back
one("""var h=res._hits[+a.dataset.hit], words=norm(q.value).split(/\\s+/).filter(Boolean); q.value='';""",
    """var h=res._hits[+a.dataset.hit], words=norm(q.value).split(/\\s+/).filter(Boolean); seen[h.d.id]=1; lastHit=+a.dataset.hit; q.blur();""")
one("""    bar.innerHTML='<span><b>'+marks.length+'</b>""",
    """    bar.innerHTML='<button type="button" class="back" data-q="back" title="Back to the search results">← Back to results ('+(res._hits?res._hits.length:0)+')</button><span><b>'+marks.length+'</b>""")
one("""var b=e.target.closest('.qbar button'); if(!b) return; var v=+b.dataset.q; if(v) step(v); else clearMarks();""",
    """var b=e.target.closest('.qbar button'); if(!b) return; if(b.dataset.q==='back') return backToResults(); var v=+b.dataset.q; if(v) step(v); else clearMarks();""")
one('<span class="vchip">Help <b>v1.0.1 r3</b></span>', '<span class="vchip">Help <b>v1.0.1 r4</b></span>')
open('/home/claude/help/new4.html', 'w').write(S); print('ok')
