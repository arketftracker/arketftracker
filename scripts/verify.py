"""Offline quality checks. Use --as-of YYYY-MM-DD to simulate a review date."""
import datetime as dt,json,sys,re,subprocess,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
if not __debug__: raise RuntimeError('Run without Python optimization')
def read(p):return (root/p).read_text()
def rows(k):return json.loads(read('data/'+k+'.json'))['records']
def hf(k):return list(map(json.loads,read('huggingface/data/'+k+'.jsonl').splitlines()))
def check():
 now=dt.date.fromisoformat(sys.argv[2]) if len(sys.argv)==3 and sys.argv[1]=='--as-of' else dt.datetime.now(dt.timezone.utc).date()
 subprocess.run(['node',str(root/'scripts/validate.cjs')],check=True)
 subprocess.run([sys.executable,str(root/'scripts/export.py'),'--check'],check=True)
 reg={s['id']:s for s in rows('source-verification')}
 meta=json.loads(read('data/faq.json'))
 for s in reg.values():
  assert s['checked']==meta['verified'] and dt.date.fromisoformat(s['checked'])<=now<=dt.date.fromisoformat(s['review_by']),('Review required',s['id'])
 for name in ['faq','facts','documents','sources']:
  a=hf(name);assert len(a)==len({x['id'] for x in a})
  assert all(x['edition']==meta['version'] and x['verified']==meta['verified'] for x in a)
  if name in ('faq','sources'):
   assert [{k:v for k,v in x.items() if k not in ('edition','verified')} for x in a]==rows('faq' if name=='faq' else 'source-verification')
 for x in hf('facts'):
  z=json.loads(x['record']);k=z.pop('collection');assert z in rows(k) and x['id']==k+'/'+z['id']
 pages={x['page']:x for x in rows('page-index')}
 assert len(pages)==len(rows('page-index'))
 for x in rows('research-publications'):
  assert all(x[k]==v for k,v in pages[x['page']].items())
  assert x['author']=='Jeff' and x['original'] in read('docs/research.md')
 for x in pages.values():assert x['date']<=meta['verified'] and reg[x['sources'][0]]['label']==x['title']
 assert all(x['combined']==x['trades']==(x['id'] not in ('PRNT','IZRL')) and x['holdings'] for x in rows('etf-coverage'))
 assert {x['id'] for x in rows('etf-coverage')}==set('ARKK ARKW ARKG ARKQ ARKF ARKX PRNT IZRL'.split())
 assert len({x['intent'] for x in rows('faq')})==len(rows('faq'))
 for x in rows('faq'):
  assert x['answer'] in read('llms-full.txt') and (not x['as_of'] or x['as_of']<=meta['verified'])
 for x in hf('documents'):
  for rel in re.findall(r'https://github.com/arketftracker/arketftracker/blob/main/([^\s)]+)',x['text']):assert (root/rel).is_file(),rel
 for p in root.rglob('*.md'):
  for u in re.findall(r'\]\(([^)]+)\)',p.read_text()):
   if not u.startswith('https://'):assert (p.parent/u).is_file(),(p,u)
 for p in root.rglob('*'):
  if p.is_file() and '.git' not in p.parts and p.suffix not in ('.pyc','.py','.cjs'):
   assert not re.search(r'github.com/[^/]+/arketftracker-research\b',p.read_text().replace('github.com/arketftracker/arketftracker-research',''))
   assert not re.search(r'/Users/|BEGIN .*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20}|@gmail\.com|localhost:',p.read_text())
 for file in ['README.md','CITATION.cff','huggingface/README.md','docs/sources.md','llms-full.txt']:
  assert '0009-0004-4782-8312' in read(file) and 'Jeff' in read(file)
 print('Verified dates, source links, coverage, document references, authorship, dataset parity and exposure checks.')
if __name__=='__main__':check()
