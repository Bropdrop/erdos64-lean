#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
#include <unordered_set>
using namespace std;
using U=uint32_t; using L=uint64_t;
int n,e; vector<U>a; L cores,connected,survivors,nodes,implied;
struct Test{U mask; unsigned bad;}; vector<Test>ts;
const array<int,5> targets={3,4,8,16,32};
unordered_set<L>seen; array<int,4>x;
bool search(int d){
 L key=d;for(int i=0;i<d;i++)key=(key<<5)|x[i];
 if(!seen.insert(key).second)return false;
 ++nodes; U branch=0; int best=100;
 for(auto [m,b]:ts){int c=0;for(int i=0;i<d;i++)c+=(m>>x[i])&1;
 if(!(b>>c&1))continue;
 bool possible=false;for(int j=c+1;j<=c+4-d;++j)if(!(b>>j&1))possible=true;
 if(!possible)return false;
 branch=m;break;}
 if(!branch){if(d==4)return true;branch=(U(1)<<e)-1;}
 auto saved=x;
 while(branch){int i=__builtin_ctz(branch);branch&=branch-1;x=saved;x[d]=i;sort(x.begin(),x.begin()+d+1);if(search(d+1))return true;}
 x=saved;return false;
}
void check(){
 ++cores; U reach=1,old=0;while(old!=reach){old=reach;for(int i=0;i<n;i++)if(reach>>i&1)reach|=a[i];}
 if(reach!=(U(1)<<n)-1)return;
 ++connected;e=0;U ix[20][20]={};for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i]>>j&1)ix[i][j]=ix[j][i]=U(1)<<e++;
 assert(e==3*n/2);implied+=L(e)*(e+1)*(e+2)*(e+3)/24;ts.clear();
 auto dfs=[&](auto&&self,int r,int u,U used,U edges,int len,int first)->void{
 if(len>=3&&(a[u]>>r&1)&&first<u){unsigned bad=0;for(int t:targets)if(t>=len&&t<=len+4)bad|=1u<<(t-len);if(bad)ts.push_back({edges|ix[u][r],bad});}
 U next=a[u]&~used&~((U(1)<<(r+1))-1);while(next){int v=__builtin_ctz(next);next&=next-1;self(self,r,v,used|(U(1)<<v),edges|ix[u][v],len+1,len==1?v:first);}};
 for(int r=0;r<n;r++)dfs(dfs,r,r,U(1)<<r,0,1,-1);
 sort(ts.begin(),ts.end(),[](auto p,auto q){return __builtin_popcount(p.mask)<__builtin_popcount(q.mask);});seen.clear();x.fill(0);
 if(search(0)){++survivors;if(survivors<=3){cerr<<"witness n="<<n<<" adj=";for(U m:a)cerr<<m<<",";cerr<<" increments=";for(int i:x)cerr<<i<<",";cerr<<endl;}}
}
void generate(int i){
 if(i==n){check();return;}
 int need=3-__builtin_popcount(a[i]);map<U,vector<int>>groups;for(int j=i+1;j<n;++j)if(__builtin_popcount(a[j])<3)groups[a[j]].push_back(j);
 vector<vector<int>>gs;for(auto&p:groups)gs.push_back(p.second);
 auto choose=[&](auto&&self,int gi,int left)->void{
 if(gi==(int)gs.size()){if(left)return;for(int j=i+1;j<n;++j)if(3-__builtin_popcount(a[j])>n-i-2)return;generate(i+1);return;}
 auto&g=gs[gi];int cap=min(left,(int)g.size());for(int k=0;k<=cap;k++){self(self,gi+1,left-k);if(k<cap){int j=g[k];a[i]|=U(1)<<j;a[j]|=U(1)<<i;}}
 for(int k=0;k<cap;++k){int j=g[k];a[i]^=U(1)<<j;a[j]^=U(1)<<i;}};choose(choose,0,need);
}
int main(int argc,char**argv){int lo=argc>1?stoi(argv[1]):4,hi=argc>2?stoi(argv[2]):16;assert(lo>=4&&lo%2==0&&hi<=20);for(n=lo;n<=hi;n+=2){a.assign(n,0);cores=connected=survivors=nodes=implied=0;generate(0);cout<<n<<" "<<cores<<" "<<connected<<" "<<implied<<" "<<nodes<<" "<<survivors<<endl;}}
