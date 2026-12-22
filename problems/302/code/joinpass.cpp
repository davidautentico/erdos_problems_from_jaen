// Feed joint cover costs into the descending prime-stage recurrence.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Row=vector<int>;
struct Arc{int dest;Row cost;};
void readrow(ifstream& in,Row& a){
    in.read(reinterpret_cast<char*>(a.data()),4*a.size());
    assert(in);
}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=5 && argc!=8 && argc!=10 && argc!=11)return 1;
    ifstream samples(argv[1],ios::binary),old(argv[2],ios::binary),file(argv[3]),blocks(argv[4],ios::binary);
    bool rotate=argc>=10,exchange=argc>=8;
    ifstream bonus1,bonus2;
    if(rotate){
        bonus1.open(argv[8],ios::binary);
        bonus2.open(argv[9],ios::binary);
    }
    ifstream discounted,trimmed,control;
    if(exchange){
        discounted.open(argv[5],ios::binary);
        trimmed.open(argv[6],ios::binary);
        control.open(argv[7],ios::binary);
    }
    Row grid,ps{3,2},exact(1782);
    for(int i=1;i<=1781;++i){
        int h,f;file>>h>>f;assert(file && h==i);
        exact[h]=h-f;
    }
    for(int i=1;i<=63000000;i+=max(1,min(1024,i/1024)))grid.push_back(i);
    for(int p=5;p<=5003;++p){
        bool prime=true;
        for(int d=2;d*d<=p;++d)if(p%d==0){prime=false;break;}
        if(prime)ps.push_back(p);
    }
    int n=grid.size(),st=ps.size();
    vector<vector<pair<int,int>>> local(318);
    if(argc==11){
        ifstream prices(argv[10]);
        int p,h,c,d,m;
        while(prices>>p>>h>>c>>d>>m){
            assert(5<=p && p<=317 && 0<=m && m<=d && d<=c);
            if(local[p].empty())local[p].resize(50001,{63000001,63000001});
            assert(h>=1 && h<=50000);
            local[p][h]={c,c-d};
        }
        assert(prices.eof());
    }
    vector<vector<Arc>> arcs(st);
    int l,r;
    while(blocks.read(reinterpret_cast<char*>(&l),4)){
        blocks.read(reinterpret_cast<char*>(&r),4);
        assert(blocks && l>=2 && l<=r && r<st);
        arcs[r].push_back({l-1,Row(n)});
        readrow(blocks,arcs[r].back().cost);
    }
    vector<Row> joint(st,Row(n));
    vector<Row> single(st,Row(n));
    Row a(n),b(n),free1(n),free2(n),plain(n),r1(n),r2(n);
    long long saving=0,jointwins=0,all=0;
    for(int j=st-1;j>=1;--j){
        samples.seekg(4LL*n*j);old.seekg(4LL*n*j);
        readrow(samples,a);readrow(old,b);
        int p=ps[j],last=0,prior=0;
        if(exchange && p>=5 && (rotate || p<773)){
            for(auto f:{&discounted,&trimmed,&control})f->seekg(4LL*n*(j-2));
            if(rotate){
                for(auto f:{&bonus1,&bonus2})f->seekg(4LL*n*(j-2));
                readrow(bonus1,r1);readrow(bonus2,r2);
            }
            readrow(discounted,free1);readrow(trimmed,free2);readrow(control,plain);
        }
        for(auto& arc:arcs[j])if(arc.dest==j-1)
            for(int i=0;i<n;++i)b[i]=min(b[i],arc.cost[i]);
        for(int i=0;i<n;++i){
            int h=grid[i];
            if(p>=5 && h<p*(p+1)/2 && h/p<=1781)b[i]=exact[h/p];
            last=max({last,a[i],joint[j][i]});
            prior=max({prior,a[i],single[j][i]});
            assert(last>=prior);
            if(last>a[i]){
                cout<<p<<" "<<h<<" "<<last<<" "<<prior<<"\n";
                ++all;
            }
            if(last>prior){++jointwins;saving+=last-prior;}
            if(j==1)continue;
            if(exchange && p<773)b[i]=min(b[i],plain[i]);
            if(rotate)b[i]=min({b[i],plain[i],free1[i],free2[i]});
            bool active=p<=317 && h<=50000 && !local[p].empty();
            if(active)b[i]=min(b[i],local[p][h].first);
            single[j-1][i]=max(single[j-1][i],prior-b[i]);
            if(exchange && p<773)b[i]=min({b[i],free1[i],free2[i]});
            if(rotate)b[i]=min({b[i],r1[i],r2[i]});
            if(active)b[i]=min(b[i],local[p][h].second);
            joint[j-1][i]=max(joint[j-1][i],last-b[i]);
            for(auto& arc:arcs[j])if(arc.dest<j-1){
                if(exchange)single[arc.dest][i]=max(single[arc.dest][i],prior-arc.cost[i]);
                joint[arc.dest][i]=max(joint[arc.dest][i],last-arc.cost[i]);
            }
        }
    }
    cerr<<"improved samples "<<all<<" joint only "<<jointwins<<" total difference "<<saving<<endl;
}
