"""Validate and package only the new P1-02 delivery; never execute historical tools."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import zipfile

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT.parent
REQUIRED = [
    'README.md', 'literature_inventory.md', 'literature_evidence_matrix.md',
    'knowledge_based_strategy_comparison.md', 'permissive_strategy_comparison.md',
    'ranking_certificate_comparison.md', 'permit_semantics_analysis.md',
    'finite_model_cases.md', 'novelty_assessment.md',
    'related_work_revision_proposal.md', 'author_decisions_required.md',
    'exhaustive_comparison/results.json', 'exhaustive_comparison/counterexamples.json',
    'exhaustive_comparison/independent_verification.json',
    'exhaustive_comparison/verification_report.md',
    'evidence/group_ab_inventory.json', 'evidence/group_c_inventory.json',
    'evidence/group_d_inventory.json',
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def put_new(p, data):
    if p.exists():
        assert p.read_bytes() == data, f'Refusing to overwrite different bytes: {p}'
    else:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--archive', required=True,
                        help='New ZIP basename under workspace artifacts; no path separators')
    args = parser.parse_args()
    assert Path(args.archive).name == args.archive and args.archive.endswith('.zip')
    destination = WORK / 'artifacts' / args.archive
    assert not destination.exists(), f'Refusing to overwrite archive {destination}'
    for name in REQUIRED:
        assert (ROOT / name).is_file(), name
    lock = load(ROOT / 'evidence/input_lock.json')
    protected = []
    for name, expected in lock['protected_before'].items():
        path = WORK / name
        actual = sha(path.read_bytes())
        assert actual == expected, f'Protected input changed: {name}'
        protected.append(dict(path=name, sha256=actual, unchanged=True))
    for item in lock['copies']:
        assert sha((ROOT / item['copy']).read_bytes()) == item['sha256'], item['copy']
    assert sha((ROOT / 'evidence/author_task_P1_02.md').read_bytes()) == lock['author_task_sha256']
    check = load(ROOT / 'exhaustive_comparison/independent_verification.json')
    assert check['status'] == 'PASS'
    assert (check['distinct_arenas'], check['question_labels'],
            check['policy_maps_checked'], check['fixed_rank_permission_maps_checked']) == (3, 4, 13, 52)
    json_paths = sorted(p for p in ROOT.rglob('*.json')
                        if p.name != 'delivery_validation.json')
    for path in json_paths:
        load(path)
    links = []
    # Validate new report links, not unchanged archived extracts or copied task text.
    for path in sorted(ROOT.glob('*.md')):
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if target.startswith(('https://', 'http://', '#')):
                continue
            local = target.split('#', 1)[0].strip('<>')
            assert (path.parent / local).exists(), f'Broken link {path.name}: {target}'
            links.append(dict(document=path.name, target=target))
    inventories = [load(ROOT / f'evidence/{name}') for name in
                   ['group_ab_inventory.json', 'group_c_inventory.json', 'group_d_inventory.json']]
    assert inventories
    validation = dict(
        status='PASS_ARTIFACT_AND_INPUT_CHECKS_WITH_DISCLOSED_LITERATURE_LIMITS',
        protected_files_checked=len(protected), protected_files=protected,
        exact_archived_copies_checked=len(lock['copies']),
        new_json_files_parsed=len(json_paths), new_report_links_checked=len(links),
        links=links, finite_model_verification=check,
        literature_status='See inventories: missing formal-version/PDF/visual checks remain UNVERIFIED; no blanket full-literature-acceptance claim',
        mathematical_generalization_status='Only the stated conditional proofs; listed cross-framework equivalences remain UNPROVEN',
        historical_execution_count=0, new_mctk_count=0, experimental_llm_api_count=0,
        write_scope='New P1_02 directory and new ZIP plus its external validation/sha only',
        author_acceptance='PENDING_AUTHOR_REVIEW; not P1 passed; no manuscript modification')
    put_new(ROOT / 'evidence/delivery_validation.json', encoded(validation))
    files = sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != 'SHA256SUMS.txt')
    assert not any('__pycache__' in p.parts for p in files)
    sums = ''.join(f'{sha(p.read_bytes())}  {p.relative_to(ROOT).as_posix()}\n' for p in files)
    put_new(ROOT / 'SHA256SUMS.txt', sums.encode('utf-8'))
    allfiles = sorted(files + [ROOT / 'SHA256SUMS.txt'])
    with zipfile.ZipFile(destination, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in allfiles:
            archive.write(path, ROOT.name + '/' + path.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(destination) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(set(archive.namelist())) == len(allfiles)
        for path in allfiles:
            member = ROOT.name + '/' + path.relative_to(ROOT).as_posix()
            assert sha(archive.read(member)) == sha(path.read_bytes()), member
    archive_hash = sha(destination.read_bytes())
    report = dict(status='PASS', archive=destination.name, sha256=archive_hash,
                  file_count=len(allfiles), zip_crc='PASS', member_sha256='PASS',
                  protected_inputs_unchanged=len(protected),
                  acceptance='AUTHOR_REVIEW_PENDING_WITH_DISCLOSED_LIMITATIONS')
    put_new(destination.with_suffix('.validation.json'), encoded(report))
    put_new(destination.with_suffix('.sha256'),
            (archive_hash + '  ' + destination.name + '\n').encode('utf-8'))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
