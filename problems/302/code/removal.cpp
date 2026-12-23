#include <iostream>
#include <vector>
#include <algorithm>
#include <array>
#include <numeric>
#include <fstream>
using namespace std;
using E=array<int,3>;
constexpr int X=719*719;
int f[X+1],sel[X+1],ok[X+1],used[X+1],pos[X+1];
vector<E> inc[X+1];
int main(int argc,char**argv){
 if(argc!=2)return 1;
 vector<int> ps{3,2},g;
 for(int p=2;p<=X;++p)if(!f[p]){
   if(p>=5 && p<=719)ps.push_back(p);
   for(int i=p;i<=X;i+=p)f[i]=p;
 }
 for(int v=2;v*v<=X;++v)for(int u=1;u<v && v*(v+u)<=X;++u)if(gcd(u,v)==1)
  for(int d=1;d*v*(u+v)<=X;++d){
    E e{d*u*v,d*u*(u+v),d*v*(u+v)};
    if(max({f[e[0]],f[e[1]],f[e[2]]})<719)for(int x:e)inc[x].push_back(e);
  }
 for(int h=1;h<=63000000;h+=clamp(h/1024,1,1024))g.push_back(h);
 ifstream ranks(argv[1],ios::binary);
 vector<vector<int>> U(ps.size(),vector<int>(g.size()));
 for(auto &a:U)if(!ranks.read((char*)a.data(),4*g.size()))return 2;
 int p,q,h,n,r=0,wins=0;
 while(cin>>p>>q>>h>>n){
   ++r;
   vector<int> s(n),o;
   for(int &x:s){cin>>x;sel[x]=r;if(f[x]<p)o.push_back(x);}
   int a=find(ps.begin(),ps.end(),p)-ps.begin(),b=find(ps.begin(),ps.end(),q)-ps.begin();
   int t=p*p-1;
   vector<int> prod=o;
   for(int x:o){ok[x]=r;pos[x]=x;}
   for(int j=a;j<=b;++j){
      int l=ps[j],m=h/l;t=min(t,(m+1)*l-1);
      for(int y=l/2+1;y<=m;++y){
        int x=y*(l-y);if(sel[x]==r)continue;
        int k=sel[l*y]==r?y:l-y;
        bool can=true;
        for(auto e:inc[k])if(e[2]<=m){
          bool other=false;for(int z:e)if(z!=k&&sel[l*z]==r)other=true;
          if(!other){can=false;break;}
        }
        if(can){ok[x]=r;pos[x]=l*k;prod.push_back(x);}
      }
   }
   auto old=[&](E e){return max({f[e[0]],f[e[1]],f[e[2]]})<p;};

   // Search a margin of twelve for simultaneous discounts.
   vector<int> tight;
   for(int i=0;g[i]<=t;++i)if(U[b][i]-U[a-1][i]>=n-12)tight.push_back(g[i]);
   if(tight.empty())continue;
   for(int x:prod)for(auto e:inc[x])if(e[2]<=tight.back()&&old(e)){
     int end=t;
     for(int y:e)if(ok[y]!=r){
       // If y is removed, either S or S with x substituted must hit its star.
       int last=0;
       for(int z:{0,x}){
          int lim=t;
          for(auto edge:inc[y])if(edge[2]<=lim&&old(edge)){
             bool hit=false;
             for(int w:edge)if(w==z||(sel[w]==r&&(!z||w!=pos[z])))hit=true;
             if(!hit)lim=edge[2]-1;
          }
          last=max(last,lim);
          if(last==t)break;
       }
       end=min(end,last);
       if(end<tight.front()||end<e[2])break;
     }
     auto k=lower_bound(tight.begin(),tight.end(),e[2]);
     if(*k<=end){
       ++wins;
       cout<<r<<" "<<end<<" "<<x;
       for(int y:e)cout<<" "<<y<<" "<<(ok[y]==r?pos[y]:0);
       cout<<endl;
     }
   }
 }
 cerr<<wins<<" candidate branches"<<endl;
}
