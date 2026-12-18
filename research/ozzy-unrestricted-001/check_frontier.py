"""Extra controls for check_ten.py. Use beside that file."""
from pathlib import Path
from runpy import run_path

ctx = run_path(str(Path(__file__).with_name('check_ten.py')))
arms = ctx['ARMS'] + ('rs','RS','pa','Pb','qc','Qd','ae','af','bg','bh')
arms += tuple(chr(256+2*i)+v+chr(257+2*i) for i,v in enumerate('cdefgh'))
outer = tuple(chr(300+2*i)+chr(256+i)+chr(301+2*i) for i in range(12))
for rows in (arms, arms+outer):
    g = ctx['graph'](rows)
    sites = ctx['eligible'](g)
    assert len(sites) == 29 and not ctx['missing'](g)
    long = set.union(*(ctx['reach'](g,s,(14,)) for s in ctx['PORTS'])) & sites
    assert len(long) == 8
    if rows != arms:
        assert all(len(g[u]) == 3+(u=='z') for u in sites)
    print(len(g),'vertices,',len(sites),'short on both sides,',len(long),'also long')
