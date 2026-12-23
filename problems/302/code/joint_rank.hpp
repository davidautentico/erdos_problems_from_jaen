#include <type_traits>
// Forward closure of the final profiles with a new list of projected ranks.
// Included after the constants and exact interval routines in sweep.cpp.
#include "band_rank.hpp"
#include "carry.hpp"
template<class Solver=BandRank> struct JointRank {
    Solver bands;
    ofstream trace;
    vector<int> rank;
    vector<vector<pair<int,int>>> anchors;
    void load(const char* path,bool all){
        rank.resize(X+1);
        anchors.resize(5004);
        ifstream in(path);
        int p,h,j,s;
        while(in>>p>>h>>j>>s){
            assert(p>=2 && p<=5003 && h>0 && h<=X && s<=j && j<=h);
            auto& a=anchors[p];
            assert(a.empty()||a.back().first<h);
            a.emplace_back(h,all?j:s);
        }
        assert(in.eof());
    }
    void step(int q,const vector<int>& floor){
        bool active=!bands.rows.empty() && q!=3 && (q<727 || is_same<Solver,Carry>::value);
        if(active)bands.prepare(q);
        size_t sample=0;
        auto& a=anchors[q];
        a.emplace_back(X+1,0);
        size_t k=0;
        Z total=0;
        int prev=0,at=1;
        for(int m=0;m<=X/q;++m){
            int z=rank[m];
            for(int i=max(1,m*q),end=min(X+1,(m+1)*q);i<end;++i){
                int split=rank[i]+z;
                int v=max({split,floor[i],rank[i-1]});
                if(a[k].first==i)v=max(v,a[k++].second);
                if(active && sample<bands.grid.size() && bands.grid[sample]==i){
                    int candidate=q==2?0:bands.proposal[sample]+z;
                    if constexpr(is_same<Solver,Carry>::value){
                        auto& g=bands.original;
                        if(g.empty() || i>=271943 || binary_search(g.begin(),g.end(),i))
                            v=max(v,candidate);
                        else if(q==719)bands.gaps[i]=max(0,candidate-v);
                    }else v=max(v,candidate);
                    ++sample;
                }
                rank[i]=v;
                int d=v-split;
                if(d!=prev){
                    if(trace.is_open()){
                        trace.write(reinterpret_cast<const char*>(&i),4);
                        trace.write(reinterpret_cast<const char*>(&d),4);
                    }
                    if(prev)total+=weight(prev,at,i);
                    at=i;prev=d;
                }
            }
        }
        if(active){
            assert(sample==bands.grid.size());
            bands.save(rank);
        }
        if(trace.is_open()){
            int zero=0;
            trace.write(reinterpret_cast<const char*>(&zero),4);
            assert(trace);
        }
        assert(k+1==a.size());
        total+=weight(prev,at,X+1);
        cout<<" ";show(total);
    }
};
