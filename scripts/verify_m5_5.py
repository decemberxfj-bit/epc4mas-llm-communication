"""Verify saved M5.5 compatible-provider/batch evidence; no HTTP or MCTK call."""
from pathlib import Path
from decimal import Decimal
from collections import Counter
import argparse,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runtime.m5.engine import TASK,packed
from runtime.m5.graph_checker import check_answer
from runtime.m5.messages import parse_delivery,analyze_candidate
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify_batch(out):
    summary=load(out/'summary.json');c=load(out/'config.json');meta=load(out/'execution.json')
    for rel,h in meta['inputs'].items():assert sha(ROOT/rel)==h,rel
    if (out/'version_note.json').is_file():assert load(out/'version_note.json').get('classification')!='INVALID_ENGINEERING_RUN','Engineering run is not the final study'
    spec=load(ROOT/'models/m5/certificate_binding.json');assert sha(ROOT/spec['certificate_path'])==spec['certificate_sha256']
    for rel,h in spec['required_input_sha256'].items():assert sha(ROOT/rel)==h,rel
    cert=load(ROOT/spec['certificate_path']);contract=load(ROOT/'models/m5/contract.json')
    raw=set(map(tuple,cert['original_edges']));safe=set(map(tuple,cert['permitted_edges']));units=load(out/'unit_results.json') if (out/'unit_results.json').is_file() else []
    calls=load(out/'budget_calls.json');newcalls=load(out/'new_calls.json')
    assert len(calls)==summary['campaign_http_attempts'] and len(newcalls)==summary['http_attempts']
    price=(Decimal(c['input_token_upper_bound'])*Decimal(c['input_price_per_million'])+Decimal(c['max_completion_tokens'])*Decimal(c['output_price_per_million']))/1000000
    assert all(Decimal(q['reserved'])==price for q in calls)
    assert sum((Decimal(q['reserved']) for q in calls),Decimal(0))==Decimal(summary['reserved_upper_cost'])<=Decimal(c['cost_cap'])
    assert len(calls)<=c['max_requests'] and len({q['id'] for q in calls})==len(calls)
    request_files=[];body_hashes=[]
    if (out/'probe/request.json').exists():request_files.append(out/'probe/request.json')
    request_files+=list((out/'units').glob('*/t*-*/request.json'))+list((out/'units').glob('*/student/request.json'))
    assert len(request_files)==len(newcalls)
    for path in request_files:
        job=load(path);body=job['body'];directory=path.parent
        # Absolute request directories differ in a reader tree; body identities
        # and their multiplicities remain portable.
        body_hashes.append(hashlib.sha256(packed(body).encode()).hexdigest());assert job['config']==c
        assert len(packed(body).encode())<=c['request_max_bytes'] and len(packed(body).encode())+1024<=c['input_token_upper_bound']
        response=load(directory/'response.json');assert response['automatic_retries']==0 and response['stdin']=='DEVNULL'
        assert 0<response['guard_seconds']<=c['http_timeout_seconds']
    assert Counter(body_hashes)==Counter(q['body_sha256'] for q in newcalls)
    event_count=0;full_count=0;valid=0
    for unit in units:
        d=out/'units'/unit['id'];u=load(d/'summary.json');assert u==unit['result']
        events=load(d/'events.json') if unit['group']!='no_discussion' else [];sid=cert['initial'][0];prefix=[sid]
        for seq,e in enumerate(events,1):
            edge=(sid,e['action'],e['next_sid']);assert edge in raw and e['seq']==seq and e['source_sid']==sid
            assert e['text']==contract['canonical_text'][e['action']] and parse_delivery(e['text'])==e['action']
            expected='http_simulation' if c['mode']=='simulation' else 'provider_live'
            assert e['source'] in {expected,'system_fallback'}
            if unit['group']=='full':
                assert edge in safe and 0<=e['rank_after']<e['rank_before'];full_count+=1
                assert e['rank_before']==cert['states'][str(sid)]['rank'] and e['rank_after']==cert['states'][str(e['next_sid'])]['rank']
                assert e['interpretations'] and all(a in cert['allowed'][str(sid)] for a in e['interpretations'])
            if e['request_id']:
                r=load(d/e['request_id']/'response.json');assert r['code']=='OK'
                assert hashlib.sha256(r['content'].encode('utf-8')).hexdigest()==e['raw_sha256']
                a=analyze_candidate(r['content'],cert['states'][str(sid)]['fields']['last_action'])
                assert set(a.actions)==set(e['interpretations']) and e['action'] in a.actions
            sid=e['next_sid'];prefix.append(sid)
        if unit['group']!='no_discussion':
            m=load(d/'monitor.json');assert m['initial_sid']==cert['initial'][0] and m['sid']==sid and m['version']==len(events)
            assert u['abstract_success']==(cert['states'][str(sid)]['fields']['terminated'] and sid in cert['goal'])
            for req in load(d/'requests.json'):
                v=req['version'];ctx=json.loads(req['context']);f=cert['states'][str(prefix[v])]['fields']
                expected=dict(task=TASK,turn=f['turn'],previous_message=events[v-1]['text'] if v else None);assert ctx==expected
                path=d/req['id']/'request.json'
                if path.is_file():
                    body=load(path)['body'];items=body.get('input',body.get('messages'));assert len(items)==2 and json.loads(items[1]['content'])==expected
                    assert body['stream'] is False and body['store'] is False and not {'previous_response_id','conversation','tools'}&set(body)
            assert load(d/'student_view.json')==dict(task=TASK,messages=[e['text'] for e in events])
            if unit['group']=='posthoc':
                assert load(d/'posthoc.json')==[dict(seq=e['seq'],complete_permitted=e['action'] in cert['allowed'][str(e['source_sid'])]) for e in events]
            counts={}
            for req in load(d/'requests.json'):counts[req['version']]=counts.get(req['version'],0)+1
            assert all(n<=2 for n in counts.values())
        student=load(d/'student_answer.json')
        if u['answer_status'] in {'VALID','INVALID','MALFORMED'}:
            response=load(d/'student/response.json');assert response['code']=='OK' and check_answer(response['content'])==student
            body=load(d/'student/request.json')['body'];items=body.get('input',body.get('messages'))
            assert len(items)==2 and json.loads(items[1]['content'])==dict(task=TASK,messages=[e['text'] for e in events])
        else:assert student['valid'] is None
        valid+=student['valid'] is True;event_count+=len(events)
        assert u['deliveries']==len(events) and u['fallback_deliveries']==sum(e['source']=='system_fallback' for e in events)
        if unit['group']=='full':assert len(events)<=4
        else:assert len(events)<=8
    assert len(units)==summary['executed_units'] and valid==summary['valid_answers']
    if summary['status']=='COMPLETED':assert len(units)==summary['planned_units']
    return dict(executed_units=len(units),events=event_count,full_permitted_events=full_count,valid_answers=valid,
                run_calls=len(newcalls),campaign_calls=len(calls),reserved_upper=summary['reserved_upper_cost'])
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run-id',required=True);a=p.parse_args()
    import re
    assert re.fullmatch(r'[A-Za-z0-9_-]+',a.run_id)
    out=ROOT/'results/m5'/a.run_id;summary=load(out/'summary.json')
    if summary['stage']=='M5.5-adapter-offline':
        for rel,h in load(out/'execution.json')['inputs'].items():assert sha(ROOT/rel)==h,rel
        for rel,h in load(out/'output_identity.json').items():assert sha(out/rel)==h,rel
        records=load(out/'case_results.json');assert all(r['passed'] for r in records)
        results=[verify_batch(out/'batches'/ca['id']) for ca in load(ROOT/'models/m5_5/cases.json')['batches']]
        if (out/'baseline_delivery_budget').is_dir():results.append(verify_batch(out/'baseline_delivery_budget'))
        actual=dict(frozen_cases=46,postimplementation_diagnostics=summary.get('postimplementation_diagnostics',0),saved_model_posts=summary['observed_model_posts'],batch_verifications=results)
    else:actual=verify_batch(out)
    if (out/'output_identity.json').is_file() and summary['stage']!='M5.5-adapter-offline':
        for rel,h in load(out/'output_identity.json').items():assert sha(out/rel)==h,rel
    print(json.dumps(dict(status='PASS',mode='saved_evidence',actual=actual,new_HTTP_calls=0,new_model_checking_runs=0,verifier_sha256=sha(Path(__file__).resolve())),ensure_ascii=False))
if __name__=='__main__':main()
