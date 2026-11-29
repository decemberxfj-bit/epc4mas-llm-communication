"""Descriptive, post-execution M6.4 analysis; sealed exports only, no HTTP."""
from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import combinations
import argparse, csv, hashlib, json
ROOT=Path(__file__).resolve().parents[1]
ARMS=['no_discussion','direct_answer','raw','posthoc','full_with_template','full_without_template']
STATES=['VALID','INVALID','UNKNOWN','NOT_TESTED_NOTE','NOT_TESTED_REVIEW']
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8',newline='\n')
def csvfile(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def scopes(u):
    yield 'all120'
    if u['measurement_version']=='v2':yield 'v2_118'
    if u['analysis_stratum']=='v2_complete_blocks':yield 'primary114'
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run-id',default='m6-4-v2-live18');p.add_argument('--out',default='results/m6/m6-4-final-analysis01');a=p.parse_args()
    src=ROOT/'results/m6'/a.run_id;out=ROOT/a.out;assert not out.exists()
    v=read(src/'verification.json');s=read(src/'summary.json');meta=read(src/'export/meta.json')
    assert v['status']=='PASS' and s['status']==meta['status']=='COMPLETE' and meta['phase']=='COMPLETE'
    units=read(src/'export/units.json');calls=read(src/'export/calls.json');reviews=read(src/'export/reviews.json')
    assert len(units)==120 and len(reviews)==116
    bycall={c['id']:c for c in calls};assert len(bycall)==len(calls)
    approved={r['unit_id'] for r in reviews if json.loads(r['payload'])['decision']=='APPROVED_NO_INSTANCE_ANSWER'}
    slots=[];unitrows=[];notes=defaultdict(list);groups={};formal_by_task=defaultdict(Counter)
    for u in units:
        unit=u['unit'];uid=unit['id'];arm=unit['arm'];comm=u.get('communication')
        events=comm['events'] if comm else [];sources=Counter(e['source'] for e in events)
        formal=comm['meta']['status'] if comm else 'NOT_APPLICABLE'
        success=formal=='FORMAL_SUCCESS';teacher_only=success and bool(events) and sources['system_substitute']==0 and sources['teacher_llm']==len(events)
        row=dict(unit_id=uid,source=unit['task_id'],block=unit['block'],arm=arm,version=u['measurement_version'],stratum=u['analysis_stratum'],
          original=u['original']['status'],note_available=int(bool(u.get('note'))),note_approved=int(uid in approved),
          note_sha256=u['note']['text_sha256'] if u.get('note') else '',communication=formal,
          interruption_reason=comm['meta'].get('reason','') if comm else '',teacher_messages=sources['teacher_llm'],
          program_messages=sources['system_substitute'],autonomous_success=int(teacher_only),
          transfer_valid=sum(x['status']=='VALID' for x in u['transfers'].values()),
          transfer_invalid=sum(x['status']=='INVALID' for x in u['transfers'].values()),
          transfer_unknown=sum(x['status']=='UNKNOWN' for x in u['transfers'].values()),
          transfer_unmeasured=sum(x['status'].startswith('NOT_TESTED') for x in u['transfers'].values()))
        assert len(u['transfers'])==3
        unitrows.append(row)
        if u.get('note'):notes[row['note_sha256']].append(dict(unit_id=uid,source=row['source'],arm=arm))
        if comm:
            ft=formal_by_task[row['source']];ft[formal]+=1;ft.update(sources)
            ft['autonomous_success']+=int(teacher_only)
            if success:ft['success_with_program']+=int(sources['system_substitute']>0)
        for scope in scopes(u):
            g=groups.setdefault(scope+'/'+arm,Counter());g['units']+=1;g['planned_target_slots']+=3
            g['original_'+row['original']]+=1;g['notes']+=row['note_available'];g['approved_notes']+=row['note_approved']
            g['communication_'+formal]+=1;g['teacher_messages']+=row['teacher_messages'];g['program_messages']+=row['program_messages']
            g['autonomous_success']+=int(teacher_only);g['units_with_program']+=int(sources['system_substitute']>0)
            g['success_with_program']+=int(success and sources['system_substitute']>0)
        for target in unit['targets']:
            result=u['transfers'][target];state=result['status'];assert state in STATES
            c=bycall.get(uid+'/transfer/target-'+target)
            code=json.loads(c['response'])['code'] if c and c['response'] else 'NO_REQUEST_NOTE' if not u.get('note') else 'NO_REQUEST_REVIEW'
            assert (c is not None)==(not state.startswith('NOT_TESTED'))
            slot=dict(unit_id=uid,source=row['source'],block=row['block'],arm=arm,version=row['version'],stratum=row['stratum'],
              target=target,status=state,response_code=code,note_sha256=row['note_sha256'],violations=','.join(result.get('violations',[])))
            slots.append(slot)
            for scope in scopes(u):groups[scope+'/'+arm]['transfer_'+state]+=1
    assert len(slots)==360
    tables={}
    for dims in [('scope','source','arm'),('scope','target','arm'),('scope','source','target','arm')]:
        counters={}
        for slot in slots:
            active=['all120']+(['v2_118'] if slot['version']=='v2' else [])+(['primary114'] if slot['stratum']=='v2_complete_blocks' else [])
            for scope in active:
                key=tuple(scope if d=='scope' else slot[d] for d in dims)
                counter=counters.setdefault(key,Counter());counter['planned']+=1;counter[slot['status']]+=1
        name='_'.join(dims);tables[name]=[dict(zip(dims,key),planned=count['planned'],**{x:count[x] for x in STATES}) for key,count in sorted(counters.items())]
    pair_details=[];pair_summaries=[]
    by_unit={(r['source'],r['block'],r['arm']):r for r in unitrows}
    for scope in ['all120','v2_118','primary114']:
        pairs=defaultdict(list)
        for task,block in sorted({(r['source'],r['block']) for r in unitrows}):
            for left,right in combinations(ARMS,2):
                l=by_unit[(task,block,left)];r=by_unit[(task,block,right)]
                eligible=lambda x:scope=='all120' or scope=='v2_118' and x['version']=='v2' or scope=='primary114' and x['stratum']=='v2_complete_blocks'
                if not (eligible(l) and eligible(r)):continue
                complete=l['transfer_valid']+l['transfer_invalid']==r['transfer_valid']+r['transfer_invalid']==3
                difference=l['transfer_valid']-r['transfer_valid'] if complete else None
                d=dict(scope=scope,source=task,block=block,left=left,right=right,left_unit=l['unit_id'],right_unit=r['unit_id'],
                  complete=int(complete),left_valid=l['transfer_valid'],right_valid=r['transfer_valid'],difference=difference)
                pair_details.append(d);pairs[(left,right)].append(d)
        for (left,right),records in pairs.items():
            diffs=[d['difference'] for d in records if d['complete']]
            pair_summaries.append(dict(scope=scope,left=left,right=right,planned_pairs=len(records),complete_pairs=len(diffs),
              excluded_pairs=len(records)-len(diffs),sum_valid_count_difference=sum(diffs),
              mean_difference_per_unit=None if not diffs else sum(diffs)/len(diffs),
              left_higher=sum(x>0 for x in diffs),equal=sum(x==0 for x in diffs),right_higher=sum(x<0 for x in diffs)))
    request_summary={}
    for role in ['teacher','answer','note','transfer']:
        selected=[c for c in calls if c['role']==role];codes=Counter();usage=Counter();missing=0
        for c in selected:
            response=json.loads(c['response']) if c['response'] else {};codes[response.get('code',c['state'])]+=1
            value=response.get('usage')
            if not value and response.get('response_text'):
                raw=json.loads(response['response_text']);value=raw.get('usage')
            if value:
                for key,alias in [('input_tokens','prompt_tokens'),('output_tokens','completion_tokens')]:
                    n=value.get(key,value.get(alias));assert type(n) is int and n>=0;usage[key]+=n
            else:missing+=1
        request_summary[role]=dict(records=len(selected),codes=dict(codes),reported_tokens=dict(usage),missing_usage=missing)
    result=dict(schema='m6.4.post-execution-descriptive.v1',source_run=a.run_id,scope='Descriptive counts, no causal or independent-student inference',
      partitions={'all120':120,'v2_118':118,'primary114':114},by_group={k:dict(g) for k,g in sorted(groups.items())},
      formal_by_source={k:dict(g) for k,g in sorted(formal_by_task.items())},requests=request_summary,
      slots=dict(Counter(x['status'] for x in slots)),unique_note_texts=len(notes),notes_available=sum(len(x) for x in notes.values()),
      note_hash_groups=dict(sorted(notes.items())),pair_summaries=pair_summaries,
      reserved_CNY=str(sum(Decimal(c['reserved']) for c in calls)),cap_CNY=meta['config']['cost_cap'],deadline=meta['deadline'],
      new_HTTP=0,new_C=0,new_CTL=0)
    files=[src/x for x in ['summary.json','verification.json','export/calls.json','export/units.json','export/reviews.json','export/meta.json']]
    files+=[Path(__file__),ROOT/'scripts/verify_m6_4_final.py',ROOT/'scripts/report_m6_4_final.py',ROOT/'docs/M6_4_ANALYSIS_PROTOCOL.md']
    assert all(f.exists() for f in files);out.mkdir()
    save(out/'input_identity.json',dict(source_run=a.run_id,files={f.relative_to(ROOT).as_posix():sha(f) for f in files},post_execution=True))
    save(out/'analysis.json',result);save(out/'slots.json',slots);save(out/'units.json',unitrows);save(out/'pair_details.json',pair_details)
    for name,rows in dict(slots=slots,units=unitrows,pair_details=pair_details,**tables).items():
        csvfile(out/(name+'.csv'),rows)
        if name in tables:save(out/(name+'.json'),rows)
    save(out/'summary.json',dict(status='ANALYZED',source_run=a.run_id,units=len(units),slots=len(slots),new_HTTP=0,new_C=0,new_CTL=0))
    print(json.dumps(dict(status='ANALYZED',source_run=a.run_id,slots=result['slots'],unique_note_texts=len(notes)),ensure_ascii=False))
if __name__=='__main__':main()
