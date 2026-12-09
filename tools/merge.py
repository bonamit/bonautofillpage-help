import json,glob,os,sys
D='/home/claude/help/i18n_help'
OVR={'s507':"⚙ Settings → <b>Language</b>: 17 languages, or <b>Automatic (browser language)</b>. Tooltips can show English below your language\n(<b>Show English in tooltips</b>). This help is also available in other languages: choose one at the top of the page."}
src={}
for f in sorted(glob.glob(D+'/src/chunk_*.json')): src.update(json.load(open(f)))
src.update(OVR)
A=json.load(open(D+'/src/attrs.json'))
keys=[l.rstrip('\n') for l in open(D+'/ui_keys.txt',encoding='utf-8')]
en=json.load(open(D+'/source_en.json'))
need=set(en['segments'])
for L in sys.argv[1:]:
    tr={}
    for f in sorted(glob.glob(f'{D}/tm_{L}/chunk_*.json')): tr.update(json.load(open(f)))
    ex=json.load(open(f'{D}/tm_{L}/extra.json'))
    assert len(ex['ui'])==len(keys),(L,len(ex['ui']),len(keys))
    seg={src[i]:t for i,t in tr.items()}
    out={'segments':seg,'attrs':{A[i]:t for i,t in ex['attrs'].items()},'ui':dict(zip(keys,ex['ui']))}
    os.makedirs(D+'/tm',exist_ok=True)
    json.dump(out,open(f'{D}/tm/{L}.json','w'),ensure_ascii=False,indent=0)
    print(L,'segs',len(seg),'missing vs source',len(need-set(seg)),'attrs',len(out['attrs']))
