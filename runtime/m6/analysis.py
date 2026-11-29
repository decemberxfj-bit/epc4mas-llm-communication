"""Small-sample exploratory summaries; only Python standard library.

Statistics describe saved M5 units under the assumptions in the M6 protocol.
They do not create new observations or establish a causal treatment effect.
"""
from math import comb, fsum
from fractions import Fraction
from collections import defaultdict

def binomial_cdf(n,k,p):
    return fsum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1))

def _root(n,k,target):
    low,high=0.,1.
    for _ in range(100):
        mid=(low+high)/2
        if binomial_cdf(n,k,mid)>target: low=mid
        else: high=mid
    return (low+high)/2

def exact_interval(k,n,alpha=.05):
    if not (type(k) is int and type(n) is int and 0<=k<=n and n>0 and 0<alpha<1):
        raise ValueError('Need integers 0 <= k <= n, n > 0, and 0 < alpha < 1')
    return [0. if k==0 else _root(n,k-1,1-alpha/2),
            1. if k==n else _root(n,k,alpha/2)]

def exact_paired(b,c):
    if any(type(x) is not int or x<0 for x in (b,c)): raise ValueError('Nonnegative pair counts required')
    n=b+c
    return float(min(Fraction(1),Fraction(2*sum(comb(n,j) for j in range(min(b,c)+1)),2**n))) if n else 1.

def holm(ps):
    adjusted=[None]*len(ps);last=0.
    for i,index in enumerate(sorted(range(len(ps)),key=lambda j:ps[j])):
        last=max(last,min(1.,(len(ps)-i)*ps[index]));adjusted[index]=last
    return adjusted

def pilot_summary(units,events,protocol):
    groups=defaultdict(list)
    for unit in units:groups[unit['group']].append(unit)
    assert set(groups)=={'no_discussion','raw','posthoc','full'}
    assert len({u['id'] for u in units})==len(units)
    assert all({u['block'] for u in us}==set(range(1,6)) and len(us)==5 for us in groups.values())
    out={}
    for name,us in groups.items():
        xs=[u['result'] for u in us];n=len(us)
        valid=sum(x['answer_valid'] is True for x in xs)
        success=sum(x['abstract_success'] is True for x in xs) if name!='no_discussion' else None
        auto=sum(x['abstract_success'] is True and x['fallback_deliveries']==0 for x in xs) if name!='no_discussion' else None
        fallback=sum(e['source']=='system_fallback' for u in us for e in events[u['id']])
        deliveries=sum(len(events[u['id']]) for u in us)
        assert fallback==sum(x['fallback_deliveries'] for x in xs)
        assert deliveries==sum(x['deliveries'] for x in xs)
        out[name]=dict(n=n,proxy_successes=success,proxy_interval=exact_interval(success,n) if success is not None else None,
            student_valid=valid,student_interval=exact_interval(valid,n),teacher_autonomous_successes=auto,
            teacher_autonomous_interval=exact_interval(auto,n) if auto is not None else None,
            fallback_deliveries=fallback,deliveries=deliveries,
            fallback_share=fallback/deliveries if deliveries else None,
            fallback_dependent_units=sum(x['fallback_deliveries']>0 for x in xs),
            unavailable_answers=sum(x['answer_status']=='UNAVAILABLE' for x in xs))
    pairs=[]
    for left,right in protocol['paired_comparisons']:
        ls={u['block']:u['result']['abstract_success'] for u in groups[left]}
        rs={u['block']:u['result']['abstract_success'] for u in groups[right]}
        table=[[0,0],[0,0]]
        for block in sorted(ls):table[int(ls[block])][int(rs[block])]+=1
        b,c=table[1][0],table[0][1]
        pairs.append(dict(left=left,right=right,table=table,table_order='rows=left false/true; columns=right false/true',
            block_count=len(ls),difference=(b-c)/len(ls),p_nominal=exact_paired(b,c),
            assumption='conditional exchangeability of discordant block pairs; not established by pilot design'))
    for item,value in zip(pairs,holm([p['p_nominal'] for p in pairs])):item['p_holm']=value
    return dict(scope=protocol['pilot_scope'],groups=out,paired_proxy=pairs,
        student_full_vs_no_discussion=dict(b=0,c=0,p_nominal=1.,note='All five in each group valid; no evidence of improvement, not equivalence.'),
        sample_unit='one complete independent invocation unit, not messages, tokens or six graph constraints',
        source_units=len(units),new_HTTP=0)
