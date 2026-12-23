// Independent enumeration for off_label.md. Bits for odd points are in
// increasing position order. Even points use the center-out visit order.
// The first pass stores at most 16 spacings up to 16 and six beyond.
// A spacing <=16 needs only the most recent 64 assigned bits.
#include <algorithm>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <atomic>
using U = unsigned long long;
using W = unsigned __int128;
struct Edge { W a,b; int k; };
std::vector<Edge> second;
int card[89],farcount[89];
U nearM[89][16];
W farM[89][6];
void prepare(){
  for(int end=5;end<=178;end++){
    for(int h=1;end-4*h>=1;h++){
      if (h==33) continue;
      if ((h%11==3 && end%11==0) || (h%11==8 && end%11==10)) continue;
      W a=0,b=0;
      for(int p=end;p>=end-4*h;p-=h){
        if(p%2) a|=W(1)<<(p/2);
        else {
          int i=p/2-1;
          int rank=i<=44 ? 2*(44-i) : 2*(i-44)-1;
          b|=W(1)<<rank;
        }
      }
      if(b){
        int k=0;
        while(b>>(k+1)) k++;
        second.push_back({a,b,k});
      }else {
        int k=end/2;
        W m=a^(W(1)<<k);

        if(h<=32) nearM[k][card[k]++]=U(m>>(k>64?k-64:0));
        else farM[k][farcount[k]++]=m;
      }
    }
  }
}
std::atomic<int> next{0};
struct Run{
  U counts[90]{},nodes=0;
  std::vector<W> ban[89][2];
  W completed;
  void complete(int k, W zeros, W ones){
    nodes++;
    if(k==89){
      for(int i=0;i<89;i++){
        int rank=i<=44 ? 2*(44-i) : 2*(i-44)-1;
        printf("%d%d",int((completed>>i)&1),int((ones>>rank)&1));
      }
      printf("\n"); fflush(stdout); std::exit(1);
    }
    bool ok=true;
    for(W mask:ban[k][0]) if((mask&zeros)==mask){ok=false;break;}
    if(ok) complete(k+1,zeros|(W(1)<<k),ones);
    ok=true;
    for(W mask:ban[k][1]) if((mask&ones)==mask){ok=false;break;}
    if(ok) complete(k+1,zeros,ones|(W(1)<<k));
  }
  void finish(W a){
    for(auto& row:ban)for(auto& x:row)x.clear();
    for(auto e:second){
      W prev=e.b-(W(1)<<e.k);
      if((e.a&a)==e.a) ban[e.k][1].push_back(prev);
      if((e.a&a)==0) ban[e.k][0].push_back(prev);
    }
    completed=a; complete(0,0,0);
  }
  void extend(int k,W a){
    counts[k]++;
    if(k==89){finish(a);return;}
    U lo=U(a>>(k>64?k-64:0));
    int no=0;
    int count=card[k];
    for(int r=0;r<count;r++){
      U m=nearM[k][r], part=m&lo;
      no|=(part==0)+2*(part==m);
      if(no==3)return;
    }
    for(int r=0;r<farcount[k];r++){
      W m=farM[k][r],part=m&a;
      no|=(part==0)+2*(part==m);
      if(no==3)return;
    }
    if(!(no&1))extend(k+1,a);
    if(!(no&2))extend(k+1,a|(W(1)<<k));
  }
  void run(){
    int n;
    while((n=next++)<128){
      U a=n*2;
      if(n%8==0)fprintf(stderr,"%d/128\n",n);
      bool ok=true;
      for(int i=0;i<4;i++)if(((a>>i)&31)==0 || ((a>>i)&31)==31)ok=false;
      if(ok)extend(8,a);
    }
  }
};
int main(){
 prepare(); Run r,s;
 std::thread t([&](){r.run();});
 s.run();t.join();
 U total=0;
 for(int k=14;k<=89;k++){printf("%d %llu\n",k,r.counts[k]+s.counts[k]);total+=r.counts[k]+s.counts[k];}
 printf("partial %llu nodes %llu\n",total,r.nodes+s.nodes);
}
