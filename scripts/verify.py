"""Verify the aggregate record in a clean checkout with Python 3.11+."""
import sys
sys.dont_write_bytecode = True
import hashlib
import documents
import records
import risk
import settlement
from records import ROOT, END, PROOF, require, sha

MANIFEST=ROOT/'proof/records.sha256'
SNAPSHOT=ROOT/'data/docs/assets/snapshot-2026-12-10'
FIXED={'.gitattributes','.gitignore','.github/workflows/verify.yml',*documents.BINDINGS,
       *(f'scripts/{name}.py' for name in ('verify','documents','records','settlement','risk'))}


def emit(path,data,build):
    if build and (not path.exists() or path.read_bytes()!=data):
        path.write_bytes(data)
    require(path.read_bytes()==data,'Mismatch '+path.relative_to(ROOT).as_posix())


def check(build=False):
    evidence,proofs=settlement.validated()
    history=[r for r in evidence if r['date']<=END]
    h=hashlib.sha256()
    for r in history:
        h.update((PROOF/'settlements'/(r['date']+'.json')).read_bytes())
    require(h.hexdigest()==documents.HISTORICAL_RECEIPTS,'Historical receipts changed')
    live,rows,_=records.output(evidence)
    dated,_,_=records.output(history)
    frozen={SNAPSHOT/p.name:v for p,v in dated.items()}
    live[ROOT/'README.md']=documents.readme(rows)
    frozen.update(risk.output(rows))
    allowed={ROOT/k for k in FIXED}|set(frozen)|set(live)|proofs
    seen=set()
    for top in ROOT.iterdir():
        if top.name=='.git':continue
        for p in [top,*top.rglob('*')] if top.is_dir() else [top]:
            require(not p.is_symlink(),'Unexpected symbolic link')
            if p==MANIFEST or not p.is_file():continue
            if p.parent==ROOT/'scripts/__pycache__' and p.suffix=='.pyc':continue
            require(p in allowed,'Unexpected file '+p.relative_to(ROOT).as_posix())
            seen.add(p)
    require(allowed-seen <= (set(live) if build else set()),'Missing publication files')
    for p,data in frozen.items():emit(p,data,False)
    for p,data in live.items():emit(p,data,build)
    if build and not MANIFEST.exists():MANIFEST.touch()
    documents.validate()
    manifest=''.join(sha(p.read_bytes())+'  '+p.relative_to(ROOT).as_posix()+'\n'
                     for p in sorted(allowed,key=lambda p:p.relative_to(ROOT).as_posix()))
    emit(MANIFEST,manifest.encode(),build)
    print(f'Verified {len(allowed)} files, {len(history)} historical dates and {len(rows)-len(history)} forward dates.')


if __name__=='__main__':
    check()
