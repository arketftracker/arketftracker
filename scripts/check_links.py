"""Check public links without credentials. Keep restricted and broken links separate."""
import json,re,subprocess,concurrent.futures,time
from pathlib import Path
root=Path(__file__).resolve().parents[1]
urls=set()
for p in [*root.glob('*.md'),*root.rglob('docs/**/*.md'),*root.glob('data/*.json'),root/'CITATION.cff',root/'LICENSE',root/'huggingface/README.md']:
 if p.is_file():urls.update(re.findall(r'https://[^\s"<>\)\]]+',p.read_text()))
def check(u):
 time.sleep(.35)
 r=subprocess.run(['curl','-q','--proto','=https','--proto-redir','=https','-sSL','--max-time','22','--max-redirs','5','-o','/dev/null','-w','%{http_code} %{url_effective}',u],capture_output=True,text=True)
 code,_,dest=r.stdout.partition(' ')
 status='unresolved' if r.returncode else 'restricted' if code in ['401','403','429','202'] else 'broken' if code not in ('200','204') else 'redirect' if dest!=u else 'ok'
 return dict(url=u,http=code,final=dest.split('?')[0],status=status)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(2) as e:
  checks=list(e.map(check,sorted(urls)))
 print(json.dumps(checks,indent=2))
 if any(x['status']!='ok' for x in checks):raise SystemExit(1)
