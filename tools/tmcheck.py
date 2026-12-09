# Check translated chunks: same markup (tags and attributes), same <kbd>/<code> text, same numbers/URLs, valid JSON, nothing left out
import json, re, sys, glob, os
H = '/home/claude/help/i18n_help'
def tags(s): return sorted(re.findall(r'</?[a-z]+(?: [^>]*)?/?>', s))
def lit(s): return sorted(re.findall(r'<(kbd|code)>(.*?)</\1>', s)) + sorted(re.findall(r'https?://\S+|[a-z]+\.example\S*|v\d+\.\d+\.\d+', s))
bad = 0
for L in sys.argv[1:]:
    n = 0
    for f in sorted(glob.glob(f'{H}/src/chunk_*.json')):
        t = f.replace('/src/', f'/tm_{L}/')
        if not os.path.exists(t): continue
        src = json.load(open(f)); tr = json.load(open(t))
        for k, en in src.items():
            if k not in tr: print(L, os.path.basename(t), k, 'MISSING'); bad += 1; continue
            if tags(en) != tags(tr[k]): print(L, k, 'TAGS', set(tags(en)) ^ set(tags(tr[k]))); bad += 1
            if lit(en) != lit(tr[k]): print(L, k, 'LITERAL', set(lit(en)) ^ set(lit(tr[k]))); bad += 1
            n += 1
    print(L, n, 'checked')
sys.exit(1 if bad else 0)
