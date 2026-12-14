// Packet 064; run with Node.js, no dependencies.
function verify() {
  const assert=(c,msg)=>{if(!c)throw Error(msg)};
  const range=n=>Array.from({length:n},(_,i)=>i);
  const rings=[range(7),range(5).map(i=>i+7),range(5).map(i=>i+12),range(7).map(i=>i+17)];
  const links=[[0,7],[2,9],[4,11],[1,12],[3,14],[5,17],[6,20]];
  const adj=range(24).map(()=>[]);
  for(const [a,b] of [...links,...rings.flatMap(r=>r.map((v,i)=>[v,r[(i+1)%r.length]]))]){adj[a].push(b);adj[b].push(a)}
  const ports=range(24).filter(i=>adj[i].length===2),group=range(24).map(i=>rings.findIndex(r=>r.includes(i)));
  const key=(a,b)=>a<b?`${a},${b}`:`${b},${a}`;
  const pkey=(p,q)=>[p,q].sort().join("|");
  const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
  const bit=i=>1n<<BigInt(i);
  const bits=x=>{const a=[];for(let i=0;x;x>>=1n,i++)if(x&1n)a.push(i);return a};
  const mix=(x,y)=>{let a=0n;for(const i of bits(x))a|=y<<BigInt(i);return a};
  const powers=range(10).map(i=>2**(i+2));
  const target=s=>{let b=0n;for(const d of s)for(const p of powers)if(p>=d)b|=bit(p-d);return b};
  const M=new Map(),S=new Map();
  for(const a of ports)for(const b of ports)if(a<b){
    const masks=new Set();
    function dfs(v,m){if(v===b){masks.add(m);return}for(const w of adj[v])if(!(m&(1<<w)))dfs(w,m|(1<<w))}
    dfs(a,1<<a);M.set(key(a,b),[...masks]);S.set(key(a,b),new Set([...masks].map(m=>pc(m)-1)));
  }
  assert(S.size===45,"port pairs");
  for(const s of S.values()){
    assert(Math.min(...s)<=7 && Math.max(...s)>=18 && Math.max(...s)<=23,"endpoint bounds");
    for(const [d,l,h] of [[1,10,14],[3,16,21],[5,13,18]])for(let t=l;t<=h;t++)assert(s.has(t)||s.has(t-d),"interval seed");
  }
  function* comps(m,k){if(k===1){yield [m];return}for(let i=0;i<=m;i++)for(const c of comps(m-i,k-1))yield [i,...c]}
  const types=[[2,5],[3,4],[2,7],[3,6],[4,5]];
  const def=c=>2*c[0]+c[1]+2*c[2]+c[3];
  function ext(c){let a=2n;for(let i=0;i<5;i++)for(let j=0;j<c[i];j++)a=(a<<BigInt(types[i][0]))|(a<<BigInt(types[i][1]));return a}
  const F=new Map([...S].map(([p,s])=>[p,target(s)]));
  const V=[],base=[],normalized=[];
  for(const m of [7,15]){
    let cases=0,fail=0;const signature=[];
    for(const c of comps(m,5)){
      const e=ext(c);
      for(const [p,s] of S){
        cases++;const bad=!(e&F.get(p));
        assert(bad===(def(c)<=Math.min(...s)-4),"near-power characterization");
        if(bad){fail++;signature.push(p+":"+c.slice(0,4).join(","));if(m===7)V.push({p,c,e});}
      }
    }
    base.push({m,cases,fail});normalized.push(signature.sort().join(";"));
  }
  assert(normalized[0]===normalized[1]&&V.length===254,"scale bijection");
  const R=new Map();
  function cross(p,q){
    const k=pkey(p,q);if(R.has(k))return R.get(k);
    const [a,b]=p.split(",").map(Number),[c,d]=q.split(",").map(Number);
    const s=new Set();
    for(const [x,y] of [[key(a,c),key(b,d)],[key(a,d),key(b,c)]])
      for(const i of M.get(x))for(const j of M.get(y))if(!(i&j))s.add(pc(i|j)-2);
    R.set(k,s);return s;
  }
  for(const p of M.keys())for(const q of M.keys())if(p<q&&new Set([...p.split(","),...q.split(",")]).size===4)assert(cross(p,q).size>0,"cross routing");
  assert(R.size===630,"630 pairings");
  const adjV=V.map(()=>new Set());let pairCases=0,pairFail=0;
  const leaf=p=>p.split(",").map(Number).map(x=>group[x]).sort().join(",");
  for(let i=0;i<V.length;i++)for(let j=0;j<i;j++){
    const a=V[i],b=V[j];if(new Set([...a.p.split(","),...b.p.split(",")]).size!==4)continue;
    pairCases++;const s=cross(a.p,b.p),bad=!(mix(a.e,b.e)&target(s));
    assert(bad===(Math.min(...s)>6+def(a.c)+def(b.c)),"pair characterization");
    if(bad){pairFail++;assert(leaf(a.p)!==leaf(b.p),"same-leaf-pair impossible");adjV[i].add(j);adjV[j].add(i)}
  }
  assert(pairCases===20022&&pairFail===680,"pair totals");
  function* matchings(v){if(!v.length){yield [];return}const [a,...r]=v;for(const b of r)for(const t of matchings(r.filter(x=>x!==b)))yield [key(a,b),...t]}
  function connected(e,i){const a=new Map(e.flatMap(p=>p.split(",").map(Number)).map(x=>[x,[]]));for(const p of [...e,...i]){const [u,v]=p.split(",").map(Number);a.get(u).push(v);a.get(v).push(u)}const seen=new Set(),stack=[a.keys().next().value];while(stack.length){const v=stack.pop();if(seen.has(v))continue;seen.add(v);stack.push(...a.get(v))}return seen.size===a.size}
  const TR=new Map();
  function triple(e){
    const k=e.slice().sort().join("|");if(TR.has(k))return TR.get(k);
    const s=new Set();const v=e.flatMap(p=>p.split(",").map(Number)).sort((a,b)=>a-b);
    for(const i of matchings(v))if(connected(e,i)){
      const [a,b,c]=i.map(p=>M.get(p)).sort((a,b)=>a.length-b.length);
      for(const x of a)for(const y of b)if(!(x&y))for(const z of c)if(!((x|y)&z))s.add(pc(x|y|z)-3)
    }
    TR.set(k,s);return s;
  }
  let tri=0,triFail=0,tri15Fail=0,quad=0;const hist={},controls=[];
  for(let i=0;i<V.length;i++)for(const j of adjV[i])if(j>i)for(const k of adjV[i])if(k>j&&adjV[j].has(k)){
    tri++;for(const l of adjV[k])if(l>k&&adjV[i].has(l)&&adjV[j].has(l))quad++;
    const ds=[V[i],V[j],V[k]],s=triple(ds.map(d=>d.p));
    let x=mix(mix(ds[0].e,ds[1].e),ds[2].e);
    if(!(x&target(s))){
      triFail++;const counts=ds.map(d=>d.c.slice(0,4).join(",")).sort().join("|");hist[counts]=(hist[counts]||0)+1;
      assert(ds.every(d=>d.c[0]===0&&d.c[2]===0&&d.c[3]===0)&&ds.reduce((n,d)=>n+d.c[1],0)<=2,"triple composition");
      if(ds.every(d=>d.c[4]===7))controls.push(ds.map(d=>d.p));
    }
    for(let t=0;t<24;t++)x=(x<<4n)|(x<<5n);
    if(!(x&target(s)))tri15Fail++;
  }
  assert(tri===584&&triFail===132&&tri15Fail===584&&quad===0&&controls.length===4,"triple totals");
  return {ports,pathMasks:[...M.values()].reduce((n,m)=>n+m.length,0),base,pairings:R.size,pairCases,pairFail,tri,triFail,tri15Fail,quad,tripleRouteCache:TR.size,tripleSurvivorTypes:hist,allHeptagonNegativeControls:controls};
}
console.log(JSON.stringify(verify(),null,2));
