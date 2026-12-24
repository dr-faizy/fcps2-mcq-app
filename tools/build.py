"""Build the website copy (index.html) from an offline update file.

The online app's "Download offline update" button makes one HTML file with the app's newest code, the question
bank and the person's progress. This script keeps the code and question bank, drops the personal part (answers,
notes, daily record, study time), writes index.html and bumps the offline cache in sw.js so installed apps fetch it.

Run from the repo root:  python3 tools/build.py path/to/FCPS-MCQ-offline-YYYY-MM-DD.html
"""
import hashlib, json, pathlib, re, sys, time

root = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
start_tag = '<script type="application/json" id="offdata">'
i = src.index(start_tag) + len(start_tag)
j = src.index('</script>', i)
data = json.loads(src[i:j])
assert data.get('chapters') and data.get('q'), 'not an offline update file'
data.update(progress={}, notes={}, plan=None, study={}, made=int(time.time() * 1000))
blob = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
(root / 'index.html').write_text(src[:i] + blob + src[j:], encoding='utf-8')

sw = (root / 'sw.js').read_text(encoding='utf-8')
ver = hashlib.sha1((root / 'index.html').read_bytes()).hexdigest()[:10]
(root / 'sw.js').write_text(re.sub(r"const C='fcps2-[^']*'", f"const C='fcps2-{ver}'", sw), encoding='utf-8')
print('index.html built:', sum(len(v) for v in data['q'].values()), 'MCQs; cache', ver)
