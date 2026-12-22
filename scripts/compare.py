"""Compare saved public snapshots with the approved candidate. Read only."""
import sys,json,hashlib,re,html
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def compare(site,profile,remote=None):
 checks={}
 for field in ('Jeff','0009-0004-4782-8312','10.5281/zenodo.25440038','10.6084/m9.figshare.35443813','github.com/arketftracker/arketftracker-research'):
  checks[field]=all(field in text for text in (site,profile,(root/'README.md').read_text()))
 if remote:
  for p in (root/'huggingface').rglob('*'):
   if not p.is_file():continue
   rel=p.relative_to(root/'huggingface');target=Path(remote)/rel
   checks[str(rel)]=target.is_file() and target.read_bytes()==p.read_bytes()
 print(json.dumps(checks,indent=2))
 return all(checks.values())
if __name__=='__main__':
 if len(sys.argv) not in [3,4]:sys.exit('Supply a public Research Center HTML snapshot, a profile README and optionally a dataset snapshot directory.')
 sys.exit(0 if compare(Path(sys.argv[1]).read_text(),Path(sys.argv[2]).read_text(),sys.argv[3] if len(sys.argv)==4 else None) else 1)
