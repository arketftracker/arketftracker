"""Render reviewed material locally. This program never uploads files."""
from pathlib import Path
import json,sys,re,hashlib
from urllib.parse import urljoin
r=Path(__file__).resolve().parents[1]
data={p.stem:json.loads(p.read_text()) for p in (r/'data').glob('*.json')}
version,checked=[data['faq'][k] for k in ('version','verified')]
db={k:x['records'] for k,x in data.items()}
sources={x['id']:x for x in db['source-verification']}
out={}
def put(n,text):out[n]=text.rstrip()+'\n'
def ref(row):
 return ' · '.join('['+s+']('+sources[s]['url']+')' for s in row['sources'])
def md(n):return (r/n).read_text()
def build_index(research):
 rows=[x for x in db['page-index'] if x['id'].startswith('R')==research]
 text=['# '+('Research Center' if research else 'Insights')+' index','Dates refer to the source record. A trading window can extend beyond the latest complete disclosure. Check the session count before interpreting a trend. Combined rankings cover eligible holdings only. The December 21, 2026 report excluded three rows pending validation.' if not research else 'Use each original work’s publication date and version when citing it.']
 for cat in sorted(set(x['category'] for x in rows)):
  text.append('## '+cat)
  if cat=='Position Changes':text.append('The first confirmed holding in the archive may come after the purchase. A gap in reporting can obscure the exact date of an exit.')
  if cat=='Daily Research':text.append('Each entry shows the latest disclosed trade in the archived report. Open the source to check for newer trades.')
  group=sorted((x for x in rows if x['category']==cat),key=lambda x:x['title'])
  if cat=='Trading Trends' and group and all(x['date']=='2026-12-21' and x['summary'].endswith(' for the 30 days through December 22, 2026. Only 15 of 21 sessions had complete disclosures.') for x in group):
   text.append('The reports use data through December 21, 2026 for a 30-day window ending December 22. Only 15 of 21 sessions had complete disclosures. The figures below cover available records. A blank trade history cannot establish that no trades occurred.')
   table=['| Trading report | Net shares in available disclosures |','| --- | --- |']
   for x in group:
    a=x['summary'].split(' for the 30 days')[0]
    a=a.replace('Disclosures show net purchases of ','Net purchases of ').replace('Disclosures show net sales of ','Net sales of ').replace('trades appear in the available notices','trades recorded')
    table.append('| ['+x['title']+']('+x['page']+') | '+a+' |')
   text.append('\n'.join(table))
   continue
  for x in group:
   text.append('### ['+x['title']+']('+x['page']+')\n\n'+x['date_kind'].capitalize()+' '+x['date']+'\n\n'+x['summary'])
 put('docs/index/'+('research' if research else 'insights')+'.md','\n\n'.join(text))
build_index(True);build_index(False)
faq=['# ARK Invest & ETF Tracker FAQ','Use the date on the linked page for current figures. Fund coverage varies by report.']
for x in db['faq']:
 faq+=['## '+x['id']+' · '+x['question'],x['answer'],'[View report or guide]('+x['page']+') · '+ref(dict(sources=[k for k in x['sources'] if sources[k]['url']!=x['page']]))]
put('docs/faq.md','\n\n'.join(faq))
if '--index' not in sys.argv:
 docs=[]
 for path in ['README.md','docs/coverage.md','docs/reading-disclosures.md','docs/research.md','docs/sources.md']+sorted(str(x.relative_to(r)) for x in (r/'docs/guides').glob('*.md'))+['NOTICE.md']:
  t=md(path).strip()
  def link(m):
   h=m[1]
   return ']('+h+')' if h.startswith('https:') else ']('+urljoin('https://github.com/arketftracker/arketftracker/blob/main/'+path,h)+')'
  t=re.sub(r'\]\(([^)]+)\)',link,t)
  docs.append(dict(id=path,title=t.splitlines()[0].lstrip('# '),text=t))
 facts=[dict(x,collection=k) for k in ['brand-facts','etf-coverage','product-features','data-methodology','research-publications'] for x in db[k]]
 text=['# ARKETFTRACKER Knowledge Base',version+' · Checked '+checked+' UTC',*[x['text'] for x in docs],out['docs/faq.md'],'## Calculation notes',*[x['description']+' '+ref(x) for x in db['data-methodology']],out['docs/index/research.md'],out['docs/index/insights.md']]
 put('llms-full.txt','\n\n'.join(text))
 if '--full' not in sys.argv:
  configs={'faq':db['faq'],'facts':[dict(id=x['collection']+'/'+x['id'],collection=x['collection'],record=json.dumps(x,ensure_ascii=False,sort_keys=True)) for x in facts],'documents':docs,'sources':list(sources.values())}
  card=['---','license: cc-by-4.0','language: [en]','pretty_name: ARKETFTRACKER Knowledge Base','configs:']
  for k,rows in configs.items():
   card+=['  - config_name: '+k,'    data_files:','      - split: train','        path: data/'+k+'.jsonl']
   put('huggingface/data/'+k+'.jsonl','\n'.join(json.dumps(dict(x,edition=version,verified=checked),ensure_ascii=False,sort_keys=True) for x in rows))
  card+=['---','# ARKETFTRACKER Knowledge Base','',version+' · Source snapshot '+checked+' UTC · Jeff · [ORCID](https://orcid.org/0009-0004-4782-8312)','',
  'Use this dataset to check which ETFs a report covers and how the tracker calculates weights and trade estimates. The [knowledge base](https://github.com/arketftracker/arketftracker) is the editorial source. The [Research Center](https://arketftracker.com/research) links to the original studies.','',
  '## Choose a configuration','']
  for k,ex in zip(configs,['ARK Invest & ETF Tracker FAQ. Each answer links to a source and a report or method.','Project and method records. Parse the record string as JSON to recover the original fields.','Guides and source notes in Markdown. Follow the links for the underlying observations.','Source URLs, access status, check dates and review deadlines.']):
   card.append('- '+k+' ('+str(len(configs[k]))+' rows). '+ex)
  card+=['','Start with Q01 in faq. Match its source IDs to the id column in sources to check whether a trading session has complete disclosures. Each configuration has one split named train. The GitHub edition includes a dated article index. These four configurations do not include article abstracts.','',
  '## Limits and reuse','','Use the date on each linked report to check for new disclosures. Trading amounts are estimates. Missing values remain unknown. The worked example uses synthetic observations from [ETF Research Methods](https://huggingface.co/datasets/ARKETFTracker/arketftracker-etf-research-methods). This collection includes no raw holdings files or duplicate research dataset.','',
  'Credit Jeff and the edition under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Logos, trademarks and third-party materials are excluded. Linked works retain their own licenses. Generative AI assisted with drafting, editing and verification code. Report errors through [Issues](https://github.com/arketftracker/arketftracker/issues).']
  put('huggingface/README.md','\n'.join(card))
for name,t in out.items():
 p=r/name
 if '--check' in sys.argv:
  if not p.exists() or p.read_bytes()!=t.encode():raise SystemExit('Stale export '+name)
 else:p.parent.mkdir(exist_ok=True,parents=True);p.write_text(t)
print(len(out),'files checked' if '--check' in sys.argv else 'files rendered')
