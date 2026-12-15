from itertools import combinations
from collections import Counter

def cycle_lengths(g):
    out=set()
    for a in range(len(g)):
        todo=[(a,1<<a,0)]
        while todo:
            v,used,d=todo.pop()
            if d>=2 and a in g[v]:out.add(d+1)
            for w in g[v]:
                if w>a and not used>>w&1:todo.append((w,used|1<<w,d+1))
    return out

def subsets(edges):
    for mask in range(1<<len(edges)):
        yield tuple(e for i,e in enumerate(edges) if mask>>i&1)

def certificate():
    # layers (0,1), (2,3,4), (5,6,7), (8,9).
    first=((0,2),(0,3),(1,4))
    mid=tuple((a,b) for a in range(2,5) for b in range(5,8))
    last=tuple((a,b) for a in range(5,8) for b in (8,9))
    counts=Counter(); witness=None
    for end in combinations(last,3):
        if len({b for a,b in end})!=2:continue
        for A in subsets(tuple(combinations(range(2,5),2))):
            for B in subsets(tuple(combinations(range(5,8),2))):
                edges=first+end+A+B
                deg=[0]*10
                for a,b in edges:deg[a]+=1;deg[b]+=1
                if max(deg)>3:continue
                need=tuple(3-deg[v] for v in range(2,8))
                if sum(need[:3])!=sum(need[3:]):continue
                for cross in combinations(mid,sum(need[:3])):
                    actual=[0]*6
                    for a,b in cross:actual[a-2]+=1;actual[b-2]+=1
                    if tuple(actual)!=need or len({b for a,b in cross})!=3:continue
                    g=[set() for _ in range(10)]
                    for a,b in edges+cross:g[a].add(b);g[b].add(a)
                    assert all(len(g[v])==3 for v in range(2,8))
                    C=cycle_lengths(g);counts['profiles']+=1
                    if 3 in C:counts['triangle']+=1
                    elif 4 in C:counts['C4']+=1
                    elif 8 in C:counts['C8']+=1;witness=edges+cross
                    else:raise AssertionError((edges,cross,C))
    print(dict(counts));print('C8-only exclusion witness',witness)
    assert counts['profiles']==counts['triangle']+counts['C4']+counts['C8']
    assert counts['C8']>0

def extra(n):
    return min(max(4*g,n-2*g-2,0) for g in range(n+1))

if __name__=='__main__':certificate();print('extra:',[extra(n) for n in range(21)])

# Exact radius assignments from packet 081. Active clusters precede singleton ports.
RADII = {
'00000': (10,8,11,13,8,8,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,7,6,6,7),
'00001': (8,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00010': (7,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00011': (39,8,12,6,14,14,8,8,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00100': (11,12,10,10,12,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,7,6,6,7),
'01000': (7,11,7,11,13,8,8,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,6,6),
'01001': (5,8,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,6,6,7,10,8,5),
'01010': (5,7,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,8,5),
'01011': (5,39,8,12,6,14,14,11,5,7,6,7,6,5,8,7,6,7,9,8,5),
'01100': (7,9,12,10,10,14,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,6,6),
'10000': (8,10,8,12,12,11,5,7,6,7,7,6,7,7,6,7,8,7,7,6,7,6,9,5,8),
}
OLD=(543,537,536,564,528,521,517,516,544,507,532)

def lower(c,r,new):
    if c==1:return 11 if r==4 else 14+2*(r-5)+(extra(r-5) if new else (r-5)//3)
    if c==2:return 8+2*(r-4)+(r-4)//4
    assert c==3
    return 33+(r-4)+(r-4)//3

def arithmetic():
    old=[];new=[]
    for key,radii in RADII.items():
        sizes=[c for f,c in zip(key,(2,2,2,3,3)) if f=='1']
        sizes += [1]*(26-sum(sizes))
        assert len(sizes)==len(radii)
        a,b=(46+sum(lower(c,r,k) for c,r in zip(sizes,radii)) for k in (False,True))
        old.append(a);new.append(b);print(key,a,b)
    assert tuple(old)==OLD
    print('new minimum',min(new),'even',2*((min(new)+1)//2))

if __name__=='__main__':arithmetic()
