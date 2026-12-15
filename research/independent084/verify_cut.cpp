#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using U=uint32_t;
using L=uint64_t;
int n;
vector<U> a;
L cores, connected, assignments, survivors;
array<L, 5> reject{};
const array<int,5> targets={3,4,8,16,32};
struct Test { U mask; unsigned bad; };
void check(){
 ++cores;
 U seen=1, old=0;
 while(seen!=old){old=seen;for(int i=0;i<n;++i)if(seen>>i&1)seen|=a[i];}
 if(seen!=(U(1)<<n)-1)return;
 ++connected;
 int e=0; U ix[20][20]={};
 for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)if(a[i]>>j&1)ix[i][j]=ix[j][i]=U(1)<<e++;
 assert(e==3*n/2);
 // Enumerate edge masks for all simple cycles whose lengths can reach a target.
 map<U,unsigned> masks;
 auto dfs=[&](auto&& self,int r,int u,U used,U edges,int len)->void{
  if(len>=3&&(a[u]>>r&1)){
   unsigned bad=0;for(int t:targets)if(t>=len&&t<=len+4)bad|=1u<<(t-len);
   if(bad)masks[edges|ix[u][r]]=bad;
  }
  U next=a[u]&~used&~((U(1)<<(r+1))-1);
  while(next){int v=__builtin_ctz(next);next&=next-1;self(self,r,v,used|(U(1)<<v),edges|ix[u][v],len+1);}
 };
 for(int r=0;r<n;++r)dfs(dfs,r,r,U(1)<<r,0,1);
 vector<Test> ts;for(auto [mask,bad]:masks)ts.push_back({mask,bad});
 // For efficiency, test cycles that prohibit zero subdivisions first, with
 // shorter cycles preferred. This ordering cannot change the result.
 sort(ts.begin(),ts.end(),[](auto x,auto y){return make_pair(!(x.bad&1),__builtin_popcount(x.mask))<make_pair(!(y.bad&1),__builtin_popcount(y.mask));});
 for(int i=0;i<e;++i)for(int j=i;j<e;++j)for(int k=j;k<e;++k)for(int l=k;l<e;++l){
  ++assignments; U p=U(1)<<i,q=U(1)<<j,r=U(1)<<k,s=U(1)<<l;
  bool ok=true;for(auto [m,b]:ts){int c=bool(m&p)+bool(m&q)+bool(m&r)+bool(m&s);if(b>>c&1){ok=false;break;}}
  if(ok){++survivors;if(survivors<=3){cerr<<"survivor n="<<n<<" a=";for(auto x:a)cerr<<x<<",";cerr<<" subdiv="<<i<<","<<j<<","<<k<<","<<l<<"\n";}}
 }
}
void generate(int i){
 if(i==n){check();return;}
 int need=3-__builtin_popcount(a[i]);
 map<U,vector<int>> groups;
 for(int j=i+1;j<n;++j)if(__builtin_popcount(a[j])<3)groups[a[j]].push_back(j);
 vector<vector<int>> gs;for(auto& [_,g]:groups)gs.push_back(g);
 auto choose=[&](auto&& self,int gi,int left)->void{
  if(gi==(int)gs.size()){
   if(left)return;
   for(int j=i+1;j<n;++j)if(3-__builtin_popcount(a[j])>n-i-2)return;
   generate(i+1);return;
  }
  auto& g=gs[gi];int cap=min(left,(int)g.size());
  for(int k=0;k<=cap;++k){
   self(self,gi+1,left-k);
   if(k<cap){int j=g[k];a[i]|=U(1)<<j;a[j]|=U(1)<<i;}
  }
  for(int k=0;k<cap;++k){int j=g[k];a[i]^=U(1)<<j;a[j]^=U(1)<<i;}
 };
 choose(choose,0,need);
}
int main(int argc,char**argv){int maxn=argc>1?stoi(argv[1]):14;assert(maxn<=20);for(n=4;n<=maxn;n+=2){a.assign(n,0);cores=connected=assignments=survivors=0;generate(0);cout<<n<<" "<<cores<<" "<<connected<<" "<<assignments<<" "<<survivors<<endl;}}
