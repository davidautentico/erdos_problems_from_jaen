// Independent primitive enumeration of every edge at each right endpoint.
#include <iostream>
#include <vector>
#include <array>
#include <fstream>
#include <numeric>
#include <algorithm>
#include <cassert>
using namespace std;
int main(int argc,char**argv){
#ifdef NDEBUG
 return 2;
#endif
 if(argc!=2)return 1;
 int H=719*719;
 vector<int> f(H+1),in(H+1),freq(H+1),ps;
 for(int p=2;p<=H;p++)if(!f[p]){
   if(p<=719)ps.push_back(p);
   for(int k=p;k<=H;k+=p)f[k]=p;
 }
 vector<vector<array<int,3>>> edges(720);
 for(int v=2;v*v<=H;v++)for(int u=1;u<v && v*(u+v)<=H;u++)if(gcd(u,v)==1){
   for(int d=1;d*v*(u+v)<=H;d++){
    int a=d*u*v,b=d*u*(u+v),c=d*v*(u+v),p=max({f[a],f[b],f[c]});
    if(p<720 && c<p*p)edges[p].push_back({a,b,c});
   }
 }
vector<int> g;
 for(int h=1;h<=63000000;h+=clamp(h/1024,1,1024))g.push_back(h);
 ifstream ranks(argv[1],ios::binary);
 vector<vector<int>> U(ps.size(),vector<int>(g.size()));
 for(auto &a:U)ranks.read((char*)a.data(),4*g.size());
 assert(ranks);
 long long gain=0;
 int p,q,h,n,r=0; long long cnt=0;
 while(cin>>p>>q>>h>>n){
   r++;
   int i=find(ps.begin(),ps.end(),p)-ps.begin(),j=find(ps.begin(),ps.end(),q)-ps.begin(),k=lower_bound(g.begin(),g.end(),h)-g.begin();
   assert(i>=2 && i<j && j<ps.size() && g[k]==h && U[j][k]-U[i-1][k]>n);
   gain+=U[j][k]-U[i-1][k]-n;
   vector<int> selected(n),all;
   int t=p*p-1;
   for(int x:ps)if(p<=x && x<=q)t=min(t,(h/x+1)*x-1);
   assert(t>=h);
   for(auto &x:selected){cin>>x;assert(cin&&x>0&&x<=h&&in[x]!=r);in[x]=r;}
   for(int x:ps)if(p<=x && x<=q)for(auto [a,b,c]:edges[x])if(c<=t){
     assert(in[a]==r||in[b]==r||in[c]==r);
     if(a%x){all.push_back(a);freq[a]++;}
     cnt++;
   }
   assert(any_of(selected.begin(),selected.end(),[&](int x){return freq[x]>=2;}));
   for(int x:all)freq[x]=0;
 }
 assert(cin.eof() && gain==13976 && r==6729 && cnt==5849101);
 cout<<gain<<" total direct surplus, "<<r<<" rows "<<cnt<<" verified\n";
}
