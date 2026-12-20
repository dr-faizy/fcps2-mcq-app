"""Build index.html from tools/template.html and data/bank.json.
Run from the repo root:  python3 tools/build.py
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root/'data'/'bank.json').read_text(encoding='utf-8'))
data.setdefault('progress', {}); data.setdefault('plan', None); data.setdefault('notes', {})
js = json.dumps(data, ensure_ascii=False, separators=(',',':')).replace('</','<\\/').replace('<!--','<\\!--')
tpl = (root/'tools'/'template.html').read_text(encoding='utf-8')
assert tpl.count('__BANK__') == 1
(root/'index.html').write_text(tpl.replace('__BANK__', js), encoding='utf-8')
# bump the offline cache name so phones pick up the new version
sw = (root/'sw.js').read_text(encoding='utf-8')
import hashlib, re
ver = hashlib.sha1((root/'index.html').read_bytes()).hexdigest()[:10]
(root/'sw.js').write_text(re.sub(r"const C='fcps2-[^']*'", f"const C='fcps2-{ver}'", sw), encoding='utf-8')
print('index.html built:', sum(len(v) for v in data['q'].values()), 'MCQs; cache', ver)
