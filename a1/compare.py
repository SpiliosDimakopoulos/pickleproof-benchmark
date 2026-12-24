"""Compares a later A1 run with the first: python a1/compare.py results/a1c"""
import sys
from facts import *
P=load(sys.argv[1],'chosen.json')
A={(r['project'],r['cls']):r for p in load('results/a1','chosen.json') for r in classes(p)}
B={(r['project'],r['cls']):r for p in P for r in classes(p)}
print('only A',[k for k in A if k not in B][:20]); print('only B',[k for k in B if k not in A][:20])
for k in A:
    if k in B:
        a,b=A[k],B[k]
        if (a['says b'],a['pool'],a['fixed'])!=(b['says b'],b['pool'],b['fixed']): print('CHG',*k,'|',a['says b'],a['pool'],a['fixed'],'->',b['says b'],b['pool'],b['fixed'],'|',(b.get('b') or {}).get('how'))
print('calls cut',[(p['project'],s['result'].get('calls_cut_at')) for p in P for s in p['b'].values() if s['result'] and s['result'].get('calls_cut_at')])
for k,b in B.items():
    kw=b['by keyword'][0]['pool'] if b['by keyword'] else '-'; w=(b.get('b')or{}).get('by_keyword')
    if b['pool'] not in FAULT and (w or kw in FAULT): print('KW',*k,b['says b'],b['pool'],'warn',w,'pool',kw)
print('says a!=b',[k for k,b in B.items() if b['says a']!=b['says b']])
