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
#include "cycles.hpp"
#include "product_relax.hpp"
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=5 && argc!=8 && argc!=10 && argc!=11 && argc!=12 && argc!=13 && argc!=14 && argc!=15)return 1;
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
    if(argc>=11){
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
    vector<Row> pairs(720);
    if(argc>=12 && string(argv[11])!="project"){
        ifstream extra(argv[11]);
        int p,m,c;
        while(extra>>p>>m>>c){
            assert(5<=p && p<=719 && p/2<m && m<p && c>0 && c<=m);
            if(pairs[p].empty())pairs[p].resize(p,63000001);
            pairs[p][m]=c;
        }
        assert(extra.eof());
    }
    auto paircost=[&](int p,int h){
        return p<=719 && !pairs[p].empty() && p*(p+1)/2<=h && h<p*p?
            pairs[p][h/p]:63000001;
    };
    bool ideal=argc==14 && string(argv[13])=="ideal";
    if(ideal){
        assert(string(argv[12])=="0");
        relax(arcs,ps,grid,exact);
    }else if(argc>=14){
        // One price applies at all regular samples through its right end.
        ifstream extra(argv[13]);
        vector<vector<pair<int,int>>> offers(st*st);
        int p,q,h,c;
        while(extra>>p>>q>>h>>c){
            int i=find(ps.begin(),ps.end(),p)-ps.begin();
            int j=find(ps.begin(),ps.end(),q)-ps.begin();
            assert(i>=2 && i<j && j<st && h>0 && h<p*p && c>0);
            offers[j*st+i].push_back({h,c});
        }
        assert(extra.eof());
        for(int j=2;j<st;++j)for(int i=2;i<j;++i){
            auto& v=offers[j*st+i];
            if(v.empty())continue;
            Row cost(n,63000001);
            for(auto [h,c]:v){
                int k=upper_bound(grid.begin(),grid.end(),h)-grid.begin()-1;
                cost[k]=min(cost[k],c);
            }
            for(int k=n-2;k>=0;--k)cost[k]=min(cost[k],cost[k+1]);
            arcs[j].push_back({i-1,std::move(cost)});
        }
    }
    if(argc==15){
        // A deletion needs an old edge present. Never extend to smaller heights.
        ifstream extra(argv[14]);
        int p,q,left,right,c;
        while(extra>>p>>q>>left>>right>>c){
            int i=find(ps.begin(),ps.end(),p)-ps.begin();
            int j=find(ps.begin(),ps.end(),q)-ps.begin();
            assert(i>=2 && i<j && j<st && 1<=left && left<=right && right<p*p && c>0);
            auto &arc=arcs[j];
            auto it=find_if(arc.begin(),arc.end(),[&](const Arc& a){
                return a.dest==i-1 && a.cost.size()==grid.size();
            });
            assert(it!=arc.end());
            for(int k=lower_bound(grid.begin(),grid.end(),left)-grid.begin();grid[k]<=right;++k)
                it->cost[k]=min(it->cost[k],c);
        }
        assert(extra.eof());
    }
    bool project=argc>=12;
    int rounds=argc>=13?stoi(argv[12]):0;
    assert(argc!=13 || rounds>0);

    vector<Row> single(st,Row(n));
    Row a(n),b(n),free1(n),free2(n),plain(n),r1(n),r2(n);
    long long saving=0,jointwins=0,all=0;
    if(rounds){
        CycleBound cap(grid,ps,samples);
        for(int j=st-1;j>=2;--j){
            old.seekg(4LL*n*j);
            readrow(old,b);
            for(auto f:{&discounted,&trimmed,&control,&bonus1,&bonus2})
                f->seekg(4LL*n*(j-2));
            readrow(discounted,free1);readrow(trimmed,free2);readrow(control,plain);
            readrow(bonus1,r1);readrow(bonus2,r2);
            for(auto& arc:arcs[j])if(arc.dest==j-1)
                for(size_t i=0;i<arc.cost.size();++i)b[i]=min(b[i],arc.cost[i]);
            int p=ps[j];
            for(int i=0;i<n;++i){
                int h=grid[i];
                if(h<p*(p+1)/2 && h/p<=1781)b[i]=exact[h/p];
                b[i]=min({b[i],plain[i],free1[i],free2[i],r1[i],r2[i]});
                if(p<=317 && h<=50000 && !local[p].empty())
                    b[i]=min(b[i],local[p][h].second);
                b[i]=min(b[i],paircost(p,h));
                assert(b[i]>=0);
            }
            single[j]=b;
        }
        for(int r=1;r<=rounds;++r){
            for(int j=st-1;j>=1;--j){
                int top=0;
                for(int i=0;i<n;++i){
                    top=max({top,joint[j][i],cap.base[j][i]+cap.gain[j][i]});
                    joint[j][i]=top;
                    if(j>1)joint[j-1][i]=max(joint[j-1][i],top-single[j][i]);
                }
                for(auto& arc:arcs[j])if(arc.dest<j-1)
                    for(int i=0;i<n;++i)
                        joint[arc.dest][i]=max(joint[arc.dest][i],joint[j][i]-arc.cost[i]);
            }
            cap.close(r,joint);
            cout.flush();
        }
        return 0;
    }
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
            for(size_t i=0;i<arc.cost.size();++i)b[i]=min(b[i],arc.cost[i]);
        for(int i=0;i<n;++i){
            int h=grid[i];
            if(p>=5 && h<p*(p+1)/2 && h/p<=1781)b[i]=exact[h/p];
            last=max({last,a[i],joint[j][i]});
            prior=max({prior,(!project || j==st-1)?a[i]:0,single[j][i]});
            assert(last>=prior);
            if(last>a[i]){
                cout<<p<<" "<<h<<" "<<last<<" "<<(project?max(a[i],prior):prior)<<"\n";
                ++all;
            }
            if(last>prior){++jointwins;saving+=last-prior;}
            if(j==1)continue;
            if(exchange && p<773)b[i]=min(b[i],plain[i]);
            if(rotate)b[i]=min({b[i],plain[i],free1[i],free2[i]});
            bool active=p<=317 && h<=50000 && !local[p].empty();
            if(active)b[i]=min(b[i],local[p][h].first);
            if(!project)single[j-1][i]=max(single[j-1][i],prior-b[i]);
            if(exchange && p<773)b[i]=min({b[i],free1[i],free2[i]});
            if(rotate)b[i]=min({b[i],r1[i],r2[i]});
            if(active)b[i]=min(b[i],local[p][h].second);
            if(project)b[i]=min(b[i],paircost(p,h));
            if(project)single[j-1][i]=max(single[j-1][i],prior-b[i]);
            joint[j-1][i]=max(joint[j-1][i],last-b[i]);
            for(auto& arc:arcs[j])if(arc.dest<j-1 && i<int(arc.cost.size())){
                if(exchange)single[arc.dest][i]=max(single[arc.dest][i],prior-arc.cost[i]);
                joint[arc.dest][i]=max(joint[arc.dest][i],last-arc.cost[i]);
            }
        }
    }
    cerr<<"improved samples "<<all;
    if(!project)cerr<<" joint only "<<jointwins<<" total difference "<<saving;
    cerr<<endl;
}
