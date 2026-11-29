"""Seal this new research delivery. No old-file writes and no model/service runs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, platform, re, sys, zipfile

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent
DEST = WORK / 'artifacts/P1_01A_perfect_recall_quantifier_alignment_20261117.zip'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def new_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')

def main():
    assert not DEST.exists(), 'Delivery ZIP already exists; do not overwrite it'
    required = ['README.md', 'strategy_quantifier_definitions.md',
        'pointwise_pr_formal_analysis.md', 'strong_pr_formal_analysis.md',
        'finite_model_comparison.md', 'results.json', 'counterexamples.json',
        'models.json', 'independent_verification.json', 'verification_report.md',
        'author_decisions_required.md', 'witness_initialization.json']
    assert all((ROOT/p).is_file() for p in required)
    lock = json.loads((ROOT/'evidence/input_lock.json').read_text(encoding='utf-8'))
    checked = []
    for name, expected in lock['protected_before'].items():
        observed = digest((WORK/name).read_bytes())
        assert expected == observed, ('Protected input changed', name)
        checked.append({'path': name, 'before_sha256': expected, 'after_sha256': observed})
    for row in lock['copies']:
        assert digest((ROOT/row['copy']).read_bytes()) == row['sha256']
    iv = json.loads((ROOT/'independent_verification.json').read_text(encoding='utf-8'))
    result = json.loads((ROOT/'results.json').read_text(encoding='utf-8'))
    assert iv['status'] == 'PASS' and iv['compared_models'] == 7840
    assert digest((ROOT/'source/enumerate_aligned.py').read_bytes()) == result['source_sha256']
    links = []
    for path in ROOT.glob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if '://' not in target and not target.startswith('#'):
                local = target.split('#')[0]
                assert (path.parent/local).exists(), ('Broken link', path.name, local)
                links.append([path.name, local])
    new_json(ROOT/'evidence/protection_verification.json', {
        'status': 'PASS', 'checked_protected_files': checked,
        'copied_evidence_byte_identity': 'PASS', 'checked_local_links': links,
        'boundary': 'Hash comparison certifies the listed archived inputs, not an unperformed audit of every workspace file.'})
    new_json(ROOT/'evidence/operation_record.json', {
        'task': 'P1-01A', 'created_utc': datetime.now(timezone.utc).isoformat(),
        'python': sys.version, 'platform': platform.platform(),
        'actions': ['Read the original P1 ZIP and verify its SHA-256 and ZIP integrity',
                    'Read both archived literature PDFs/text and D1 source definitions',
                    'Prove the aligned single-controller reachability decision method',
                    'Run new finite-model enumeration and independent total-belief-policy checker',
                    'Write new research files, verify protected inputs, and build new archive'],
        'enumeration_command': 'python -B P1_01A_perfect_recall_quantifier_alignment/source/enumerate_aligned.py --output P1_01A_perfect_recall_quantifier_alignment',
        'checker_command': 'python -B P1_01A_perfect_recall_quantifier_alignment/source/verify_aligned.py',
        'reader_commands': ['python -B P1_01A_perfect_recall_quantifier_alignment/source/enumerate_aligned.py --output P1_01A_reader_results01',
                            'python -B P1_01A_perfect_recall_quantifier_alignment/source/verify_aligned.py --results-dir P1_01A_reader_results01'],
        'old_scripts_executed': False, 'new_mctk_runs': 0, 'new_llm_api_requests': 0,
        'd1_or_historical_data_modified': False,
        'status': 'AWAITING_AUTHOR_REVIEW'})
    files = sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != 'SHA256SUMS.txt')
    checksums = ''.join(f'{digest(p.read_bytes())}  {p.relative_to(ROOT).as_posix()}\n' for p in files)
    (ROOT/'SHA256SUMS.txt').write_text(checksums, encoding='utf-8', newline='\n')
    files = sorted(p for p in ROOT.rglob('*') if p.is_file())
    with zipfile.ZipFile(DEST, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in files:
            info = zipfile.ZipInfo(ROOT.name+'/'+p.relative_to(ROOT).as_posix(), (2026,11,17,0,0,0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes(), compresslevel=9)
    with zipfile.ZipFile(DEST) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == len(files) == len(set(z.namelist()))
        for p in files:
            assert z.read(ROOT.name+'/'+p.relative_to(ROOT).as_posix()) == p.read_bytes()
        manifest = z.read(ROOT.name+'/SHA256SUMS.txt').decode('utf-8')
        for line in manifest.splitlines():
            expected, name = line.split('  ',1)
            assert digest(z.read(ROOT.name+'/'+name)) == expected
    zh = digest(DEST.read_bytes())
    DEST.with_suffix('.zip.sha256').write_text(zh+'  '+DEST.name+'\n',encoding='utf-8')
    validation = {'status':'PASS','archive':DEST.name,'sha256':zh,'zip_members':len(files),
                  'manifest_entries':len(files)-1,'zip_crc':'PASS','all_member_sha256':'PASS',
                  'byte_equal_to_delivery_directory':'PASS','protected_files':len(checked),
                  'author_status':'AWAITING_AUTHOR_REVIEW'}
    new_json(DEST.with_suffix('.zip.validation.json'), validation)
    print(json.dumps(validation,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
