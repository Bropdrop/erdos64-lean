"""Independent graph-side cycle and path DFS; shares transfer templates."""
import verify as t

def expand(g,ends,n,e):
    off=len(g);h=list(g)+[0]*(n-6);new=[None]*3
    for a,b,w in e:
        if a>=6 and b>=6:u,v=off+a-6,off+b-6
        elif a<3 and b>=6:u,v=ends[a],off+b-6
        elif a<3 and 3<=b<6:new[b-3]=ends[a];continue
        elif a>=6 and 3<=b<6:new[b-3]=off+a-6;continue
        else:raise AssertionError((a,b,w))
        if u<0:continue
        assert u!=v and not h[u]>>v&1
        h[u]|=1<<v;h[v]|=1<<u
    assert len(set(new))==3 and all(x is not None for x in new)
    assert all(a.bit_count()<=3 for a in h)
    return h,new

def hit(g,start):
    def dfs(v,seen,d):
        if g[v]>>start&1 and d in (3,7,15):return True
        if d==15:return False
        opts=g[v]&~seen
        while opts:
            b=opts&-opts;opts^=b
            if dfs(b.bit_length()-1,seen|b,d+1):return True
        return False
    return dfs(start,1<<start,0)

def spectrum(g,a,b):
    if a<0 or b<0:return 0
    out=0
    def dfs(v,seen,d):
        nonlocal out
        if v==b:out|=1<<(d+2);return
        if d==t.CAP-2:return
        opts=g[v]&~seen
        while opts:
            bit=opts&-opts;opts^=bit;dfs(bit.bit_length()-1,seen|bit,d+1)
    dfs(a,1<<a,0);return out

def run():
    ts=t.compile_templates(8);states={(-1,0,0,0):([],[-1,-2,-3])};total=0
    for d in range(1,10):
        nxt={};checks=passed=0
        for s,(g,ends) in states.items():
            for k,(name,n,e) in ts.items():
                if k[0]>=0 and k[0]==s[0]:continue
                checks+=1;pred=t.step(s,k);h,new=expand(g,ends,n,e)
                forbidden=any(hit(h,i) for i in range(len(g),len(h)))
                assert forbidden==(pred is None),(d,s,name)
                if forbidden:continue
                passed+=1
                assert pred[1:]==tuple(spectrum(h,new[a],new[b]) for a,b in t.P),(d,s,name)
                p=min(t.PERMS,key=lambda p:t.reorder(pred,p))
                nxt.setdefault(t.canon(pred),(h,[new[i] for i in p]))
        total+=checks;print(d,checks,passed,len(nxt),flush=True);states=nxt
    assert not states
    print('checked',total)
if __name__=='__main__':run()
