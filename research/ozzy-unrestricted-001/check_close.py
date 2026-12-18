"""Direct graph checks of the switching criterion and a negative control."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def graph(lines):
    adj = {}
    for line in lines:
        for u,v in zip(line,line[1:]):
            assert u != v
            adj.setdefault(u,set()).add(v)
            adj.setdefault(v,set()).add(u)
    return adj


def paths(adj, s, t):
    todo = [(s,)]
    while todo:
        p = todo.pop()
        if p[-1] == t:
            yield p
        else:
            todo.extend(p+(v,) for v in adj[p[-1]] if v not in p)


def spectrum(g):
    # Fix the least vertex and break orientation by the neighbors at it.
    ans = Counter()
    for u in g:
        rest = {v:{z for z in g[v] if z>u} for v in g if v>u}
        for a,b in combinations([v for v in g[u] if v>u],2):
            for p in paths(rest,a,b):
                ans[len(p)+1] += 1
    return ans


def dy(n):
    return n>=4 and n & (n-1)==0


def alternatives(size, starts, old, new):
    lines = [list(range(size))+[0]]
    fresh = size
    for start,n,m in zip(starts,old,new,strict=True):
        assert start+n < size
        lines.append([start]+list(range(fresh,fresh+m-1))+[start+n])
        fresh += m-1
    return graph(lines)


def stress():
    pairs = singles = intervals = 0
    for P in (16,32,64):
        for h,k in combinations_with_replacement(range(1,7),2):
            if (2*h+1)+(2*k+1)>16:
                continue
            # Replace shorter arcs on a cycle of length P-1 + P-1.
            # Also test shorter replacements on a P-1 + 3 cycle.
            for n,at,old,new,target in [
                    (2*P-2,(0,P-1),(h,k),(h+1,k+1),2*P),
                    (P+2,(0,h+2),(h+1,k+1),(h,k),P)]:
                lengths = spectrum(alternatives(n,at,old,new))
                expected = Counter([2*h+1,2*k+1])
                expected.update(n+sum(t) for t in product(
                    *[(0,y-x) for x,y in zip(old,new)]))
                assert lengths==expected and [s for s in lengths if dy(s)]==[target]
                pairs += 1
                for i in (0,1):
                    trial = alternatives(n,[at[i]],[old[i]],[new[i]])
                    # Dropping one odd cycle leaves a nonpower gap.
                    assert not any(dy(s) for s in spectrum(trial))
                    singles += 1
        for d in range(1,8):
            # Two unit and two double shortenings. Use 2-edge and 4-edge
            # old arcs respectively. The little cycles have length 3 and 6.
            n = P-1+d
            lengths = spectrum(alternatives(n,(0,3,6,11),(2,2,4,4),(1,1,2,2)))
            assert all(n-j in lengths for j in range(7)) and P in lengths
            intervals += 1
    print('Paired switches',pairs,'single-switch controls',singles,'interval tests',intervals)


def control():
    rows = ('AxrB','AzsB','ApqB','CyRD','CzSD','CPQD')
    core = rows+('rs','RS','pa','Pb','qc','Qd','ae','af','bg','bh')
    g = graph(core)
    assert len(g)==23 and set(spectrum(g))=={3,5,6,7}
    assert all(len(g[u])==(2 if u in 'xy' else 1 if u in 'cdefgh'
                          else 4 if u=='z' else 3) for u in g)
    base = graph(rows)
    selections = [p for p in paths(g,'x','y') if dy(len(p)-1)]
    assert len(selections)==6 and graph(selections)==base
    for a,b in combinations("ArCR",2):
        assert any(len(p) in (2,4,8) and not set(p)&set('xy') for p in paths(g,a,b))
    for t in 'cdefgh':
        assert sorted(min(len(p)-1 for p in paths(g,t,u)) for u in 'xy')==[4,6]

    # Give each root two children. Every eligible vertex is now visible.
    leaves = ('jcK','ldL','neN','ofO','igI','uhU')
    h = graph(core+leaves)
    assert len(h)==35 and spectrum(h)==spectrum(g)
    for w in ('xApqBrszSRDQPbgi','xrsBqpAzSRDQPbgi'):
        assert len(set(w))==len(w)==16 and 'y' not in w
        assert all(v in h[u] for u,v in zip(w,w[1:]))
    assert [min(len(p)-1 for p in paths(h,t,'i')) for t in 'xy']==[7,5]
    sites = set(h)-set('xyArCR')
    long = set()
    for v in sites:
        for t,s in ('xy','yx'):
            lengths = {len(p)-1 for p in paths(h,t,v) if s not in p}
            assert {3,7}&lengths
            if 15 in lengths:
                long.add(v)
    assert len(sites)==29 and len(long)==8 and 'i' in long
    print('Double theta',len(g),'core vertices',len(sites),'eligible',len(long),'with 15')
    print('Core cycles',sorted(spectrum(g).items()))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O')
    stress()
    control()
