"""Four prescribed paths in one gap between consecutive singleton layers. No third-party imports."""
from itertools import product
if not __debug__:
    raise RuntimeError("Run without -O")


def partitions(n):
    if n == 0:
        yield ()
        return
    for p in partitions(n-1):
        for j in range(max(p,default=-1)+2):
            yield p+(j,)


def avoids(layers):
    adj = {}
    for cell in range(4):
        for k in range(len(layers)-1):
            a,b = (k,layers[k][cell]),(k+1,layers[k+1][cell])
            adj.setdefault(a,set()).add(b)
            adj.setdefault(b,set()).add(a)
    # Start every cycle at its least vertex. At most 18 vertices occur.
    for v in adj:
        todo=[(v,)]
        while todo:
            p=todo.pop()
            if len(p) in (4,8,16) and v in adj[p[-1]]:
                return False
            todo.extend(p+(z,) for z in adj[p[-1]] if z>v and z not in p)
    lengths = set()
    todo = [((0,0),)]
    while todo:
        p = todo.pop()
        if p[-1] == (len(layers)-1,0):
            lengths.add(len(p)-1)
        else:
            todo.extend(p+(z,) for z in adj[p[-1]] if z not in p)
    assert lengths == {6,10,14}, lengths
    return True


def run():
    left,right,one=(0,0,1,1),(0,1,0,1),(0,0,0,0)
    parts=list(partitions(4))
    assert len(parts)==len(set(parts))==15
    for gap,expected in [(3,0),(5,0),(6,4)]:
        outcomes=[]
        for middle in product(parts,repeat=gap-3):
            if one in middle:
                continue
            if avoids([one,left,*middle,right,one]):
                outcomes.append(middle)
        assert len(outcomes)==expected
        print(gap,len(outcomes),outcomes)


if __name__=='__main__':
    run()
