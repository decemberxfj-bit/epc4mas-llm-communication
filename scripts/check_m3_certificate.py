#!/usr/bin/env python3
"""Check one saved native certificate against the independent original graph."""
from pathlib import Path
import argparse,json,hashlib
from m3_extra_cases import get
from m3_cases import raw_edges,goal_states
from verify_m1 import state_key

def check(data):
    c=get(data['case']);states={int(k):v for k,v in data['states'].items()}
    original={state_key(c['fields'](s)):s for s in c['states']}
    assert {state_key(v['fields']) for v in states.values()}==set(original)
    assert len(states)==len(original)
    sid={original[state_key(v['fields'])]:k for k,v in states.items()}
    edges={tuple(e) for e in data['original_edges']};permitted={tuple(e) for e in data['permitted_edges']}
    assert edges=={(sid[s],a,sid[t]) for s,a,t in raw_edges(c)},'Incomplete/forged original graph'
    rank={s:v['rank'] for s,v in states.items() if v['rank'] is not None}
    success={sid[s] for s in c['success']}
    assert {s for s,k in rank.items() if k==0}==success
    assert set(data['initial'])=={sid[s] for s in c['initial']} and set(data['initial'])<=rank.keys()
    assert permitted<=edges,'Forged transition'
    assert set(data['terminal'])=={sid[s] for s in c['states'] if c['terminal'](s)}
    assert set(data['goal'])=={sid[s] for s in goal_states(c)}
    allowed={k:set(v) for k,v in data['allowed'].items()}
    expected_permitted=set()
    for s in c['states']:
        source=sid[s]
        if source in success:
            ts={(source,a,sid[t]) for a,targets in c['edges'][s].items() for t in targets}
            assert ts and all(t in success for _,_,t in ts),'Success not preserved'
            expected_permitted|=ts
        elif source in rank:
            speaker=c['speaker'](s);choices=allowed.get(str(source),set());assert choices,'No allowed action'
            assert rank[source]>0
            for t in c['states']:
                if c['observe'](speaker,t)==c['observe'](speaker,s):
                    assert allowed.get(str(sid[t]),set())==choices,'Observation-inconsistent choices'
                    assert rank.get(sid[t])==rank[source],'Hidden rank distinction'
                    for action in choices:
                        posts=c['edges'][t].get(action,set());assert posts,'Unknown enabledness'
                        assert all(sid[u] in rank and rank[sid[u]]<rank[source] for u in posts),'No universal progress'
            for action in choices:expected_permitted|={(source,action,sid[t]) for t in c['edges'][s][action]}
        else:assert not allowed.get(str(source),set()),'Uncertified state has allowed actions'
    assert permitted==expected_permitted,'Missing or extra permitted edge'
    return dict(status='PASS',case=data['case'],states=len(states),certified=len(rank),original_edges=len(edges),permitted_edges=len(permitted),initial_message_bound=max(rank[s] for s in data['initial']))

def main():
    p=argparse.ArgumentParser();p.add_argument('--file',required=True);a=p.parse_args()
    path=Path(a.file);data=json.loads(path.read_text(encoding='utf-8'));root=Path(__file__).resolve().parents[1]
    for rel,h in data['input_sha256'].items():assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==h,rel
    print(json.dumps(check(data),ensure_ascii=False))
if __name__=='__main__':main()
