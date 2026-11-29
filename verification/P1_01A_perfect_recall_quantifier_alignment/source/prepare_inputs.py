"""Archive exact input bytes for P1-01A; no network or historical execution."""
from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent
OLD = WORK / 'P1_01_uniform_strategy_comparison'
ZIP = WORK / 'artifacts/P1_01_uniform_strategy_comparison_20261117.zip'
D1 = WORK / 'artifacts/IEEE_Access_v0.4_D1_final_acceptance_20261117.zip'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def save_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise RuntimeError(f'Existing different bytes: {path}')
    else:
        path.write_bytes(data)

def main():
    assert sha(ZIP.read_bytes()) == 'b17531dde5ca10ef9fdc38d2ac31c9b34425ef456beedb7b88439f60eec78241'
    assert sha(D1.read_bytes()) == '1b2db5712bc99888e8aef22525e2c297eb5e924780340d9ee1a0e7b806776b57'
    protected = {str(p.relative_to(WORK)).replace('\\','/'): sha(p.read_bytes())
                 for p in sorted(OLD.rglob('*')) if p.is_file()}
    for p in (ZIP, D1):
        protected[p.relative_to(WORK).as_posix()] = sha(p.read_bytes())
    copied = []
    selections = {
        'exhaustive_comparison/results.json': 'evidence/p1_baseline/results.json',
        'exhaustive_comparison/counterexamples.json': 'evidence/p1_baseline/counterexamples.json',
        'exhaustive_comparison/source/enumerate_models.py': 'evidence/p1_baseline/old_enumerate_models.py',
        'exhaustive_comparison/verification_report.md': 'evidence/p1_baseline/verification_report.md',
        'exhaustive_comparison/independent_verification.json': 'evidence/p1_baseline/independent_verification.json',
        'evidence/input_lock.json': 'evidence/p1_baseline/d1_input_lock.json',
    }
    for p in sorted((OLD/'evidence/literature').glob('*')):
        if p.is_file():
            selections[p.relative_to(OLD).as_posix()] = 'evidence/literature/' + p.name
    for p in sorted((OLD/'evidence/d1_source').glob('*.tex')):
        selections[p.relative_to(OLD).as_posix()] = 'evidence/d1_source/' + p.name
    with zipfile.ZipFile(ZIP) as z:
        assert z.testzip() is None
        for src, dest in selections.items():
            data = z.read('P1_01_uniform_strategy_comparison/' + src)
            assert data == (OLD/src).read_bytes()
            save_new(ROOT/dest, data)
            copied.append({'archive_member': 'P1_01_uniform_strategy_comparison/'+src,
                           'copy': dest, 'sha256': sha(data)})
    record = {'task': 'P1-01A', 'status': 'INPUTS_VERIFIED',
              'baseline_archive': str(ZIP.relative_to(WORK)).replace('\\','/'),
              'baseline_sha256': sha(ZIP.read_bytes()),
              'd1_archive': str(D1.relative_to(WORK)).replace('\\','/'),
              'd1_sha256': sha(D1.read_bytes()),
              'copies': copied, 'protected_before': protected,
              'scope': 'New mathematical comparison only; no old script, MCTK, or LLM execution.'}
    save_new(ROOT/'evidence/input_lock.json', (json.dumps(record,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
    print(json.dumps({'status': 'PASS', 'copied': len(copied), 'protected': len(protected)}))

if __name__ == '__main__':
    main()
