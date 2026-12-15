#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
using namespace std;
const int IN[2][3]={{0,1,2},{0,1,3}}, OUT[2][3]={{0,1,2},{0,2,3}};
const int E[2][3][2]={{{0,3},{1,3},{2,3}},{{0,1},{1,2},{2,3}}};
uint64_t adj[64]; unsigned long long tested[17],surv[17],hits[17][6];int bound; string word; string example[17];
struct Stub{int v;bool old;};
void edge(int a,int b){if(a<0||b<0)return;assert(a!=b);adj[a]^=1ULL<<b;adj[b]^=1ULL<<a;}
bool walk(int s,int v,int left,uint64_t seen){if(left==1)return (adj[v]>>s)&1;uint64_t ns=adj[v]&~seen;while(ns){int w=__builtin_ctzll(ns);ns&=ns-1;if(walk(s,w,left-1,seen|(1ULL<<w)))return true;}return false;}
int hit(int start,int end){for(int k=2;k<=5;k++){int len=1<<k;if(len>end)break;for(int s=start;s<end;s++)if(walk(s,s,len,1ULL<<s))return k;}return 0;}
void extend(int d,int n,array<Stub,3> f);
void check(int d,int n,int m,array<Stub,3> f,char c){++tested[d+1];int h=hit(n,n+m);if(h){++hits[d+1][h];return;}++surv[d+1];word+=c;example[d+1]=word;if(d+1<bound)extend(d+1,n+m,f);word.pop_back();}
void extend(int d,int n,array<Stub,3> f){
 edge(n,n+1);for(int b=0;b<3;b++)if(!f[b].old){int j=0;for(int i=0;i<3;i++)if(i!=b)edge(f[i].v,n+j++);check(d,n,2,{{{f[b].v,true},{n,false},{n+1,false}}},'2');j=0;for(int i=0;i<3;i++)if(i!=b)edge(f[i].v,n+j++);if(!d)break;}edge(n,n+1);
 for(int t=0;t<2;t++){for(auto &e:E[t])edge(n+e[0],n+e[1]);array<int,3> p={0,1,2};do{for(int i=0;i<3;i++)edge(f[i].v,n+IN[t][p[i]]);check(d,n,4,{{{n+OUT[t][0],false},{n+OUT[t][1],false},{n+OUT[t][2],false}}},t?'P':'S');for(int i=0;i<3;i++)edge(f[i].v,n+IN[t][p[i]]);if(!d||!t)break;}while(next_permutation(p.begin(),p.end()));for(auto &e:E[t])edge(n+e[0],n+e[1]);}
}
int main(int argc,char**argv){bound=argc>1?stoi(argv[1]):12;assert(bound>=1&&bound<=16);extend(0,0,{{{-1,false},{-2,false},{-3,false}}});for(int d=1;d<=bound;d++){cout<<d<<" "<<tested[d]<<" "<<surv[d];for(int k=2;k<=5;k++)cout<<" "<<hits[d][k];cout<<" "<<example[d]<<"\n";}}
