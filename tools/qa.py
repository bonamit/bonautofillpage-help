import json,re,sys,glob
D='/home/claude/help/i18n_help'
src={}
for f in sorted(glob.glob(D+'/src/chunk_*.json')): src.update(json.load(open(f)))
def plain(s): return (lambda x: x.translate(str.maketrans('০১২৩৪৫৬৭৮৯','0123456789')))(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<(kbd|code)[^>]*>.*?</\1>',' ',s))).strip())
out={}
for L in sys.argv[1:]:
    tr={}
    for f in sorted(glob.glob(f'{D}/tm_{L}/chunk_*.json')): tr.update(json.load(open(f)))
    g=json.load(open(f'{D}/gloss_{L}.json'))
    r={'1_structure':'tmcheck','2_coverage':len(set(src)-set(tr))}
    # 3 glossary: an extension label in <b> in English → its translation appears in the target
    miss=[];tot=0
    for i,e in src.items():
        for b in re.findall(r'<b>([^<]{3,40})</b>',e):
            if b in g and g[b]!=b:
                tot+=1
                if g[b] not in tr[i] and g[b].rstrip('…') not in tr[i]: miss.append((i,b,g[b]))
    r['3_glossary']=f'{tot-len(miss)}/{tot}'; r['3_list']=miss
    # 4 untranslated: long English sentence identical in target
    same=[i for i,e in src.items() if len(plain(e).split())>=5 and plain(e)==plain(tr[i])]
    r['4_untranslated']=same
    # 5 length ratio outliers
    rat=[(i,round(len(plain(tr[i]))/max(1,len(plain(e))),2)) for i,e in src.items() if len(plain(e))>40]
    r['5_len_outliers']=[x for x in rat if x[1]<0.5 or x[1]>2.2]
    # 6 numbers kept
    num=[i for i,e in src.items() if sorted(re.findall(r'\d+',plain(e)))!=sorted(re.findall(r'\d+',plain(tr[i])))]
    r['6_numbers']=num
    out[L]=r
    print(L,'cov',r['2_coverage'],'gloss',r['3_glossary'],'untr',len(same),'len',len(r['5_len_outliers']),'nums',len(num))
json.dump(out,open(D+'/qa_report.json','w'),ensure_ascii=False,indent=1)
