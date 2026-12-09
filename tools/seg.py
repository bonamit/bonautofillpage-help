# Help translation: find the translatable pieces of the help page (one per paragraph, list item, cell, heading…),
# keeping inline markup (<b>, <a>, <code>, <kbd> …) inside the piece so word order can change per language.
import re, json, sys
from bs4 import BeautifulSoup, NavigableString, Comment
INLINE = {'b', 'strong', 'i', 'em', 'a', 'code', 'kbd', 'span', 'small', 'mark', 's', 'u', 'br', 'img', 'sup', 'sub', 'abbr', 'q', 'time', 'bdi'}
SKIP = {'script', 'style', 'template', 'svg', 'code', 'kbd', 'pre'}
ATTRS = ('alt', 'title', 'aria-label', 'placeholder', 'data-tip')
def has_text(el):
    return any(isinstance(t, NavigableString) and not isinstance(t, Comment) and re.search(r'[A-Za-z]', t) and not any(p.name in SKIP for p in t.parents if p is not el and p is not None)
               for t in el.descendants)
def inline_only(el):
    return all(isinstance(c, NavigableString) or c.name in INLINE for c in el.children)
def segments(soup):
    out = []
    def walk(el):
        for c in el.children:
            if isinstance(c, NavigableString) or c.name in SKIP: continue
            if c.get('translate') == 'no' or 'notranslate' in (c.get('class') or []): continue
            if inline_only(c):
                if has_text(c): out.append(c)
            else:
                # loose text mixed with blocks: wrap runs of inline content as their own pieces
                run = []
                def flush():
                    if run and any((isinstance(x, NavigableString) and re.search(r'[A-Za-z]', x)) or (not isinstance(x, NavigableString) and has_text(x)) for x in run):
                        w = soup.new_tag('span'); w['data-seg'] = '1'; run[0].insert_before(w)
                        for x in list(run): w.append(x.extract())
                        out.append(w)
                    run.clear()
                for x in list(c.children):
                    if isinstance(x, Comment): continue
                    if isinstance(x, NavigableString) or x.name in INLINE: run.append(x)
                    else: flush(); walk_one(x)
                flush()
    def walk_one(x):
        if x.name in SKIP or x.get('translate') == 'no': return
        if inline_only(x):
            if has_text(x): out.append(x)
        else: walk(x)  # its children
        return
    walk(soup.body)
    return out
def key(el): return el.decode_contents().strip()
def load(path):
    s = open(path).read()
    s2 = re.sub(r'<template id="removed-versions">.*?</template>', '<template id="removed-versions"></template>', s, flags=re.S)
    return s, BeautifulSoup(s2, 'html.parser')
if __name__ == '__main__':
    s, soup = load('/home/claude/help/new6.html')
    segs = segments(soup); keys = list(dict.fromkeys(key(e) for e in segs))
    attrs = sorted({e[a] for a in ATTRS for e in soup.body.find_all(attrs={a: True}) if re.search(r'[A-Za-z]{2}', e[a]) and not e[a].startswith('data:')})
    keys = [re.sub(r'src="data:image/[^"]+"', 'src="IMG"', k) for k in keys]
    json.dump({'segments': keys, 'attrs': attrs}, open('/home/claude/help/i18n_help/source_en.json', 'w'), ensure_ascii=False, indent=0)
    print(len(segs), 'pieces', len(keys), 'unique', sum(len(re.sub('<[^>]+>', ' ', k).split()) for k in keys), 'words;', len(attrs), 'attributes')
