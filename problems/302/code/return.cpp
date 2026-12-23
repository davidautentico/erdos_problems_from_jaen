// Forward closure starting with the propagated trace, with new anchors.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Z=__int128;
const Z G=Z(1000000000000LL)*1000000000000LL;
constexpr int X=63000000;
#include "band_rank.hpp"
#include "carry.hpp"
Z weight(int v,int a,int b){
    Z x=G*v,y=Z(a)*b;
    return x/y*(b-a)+(x%y)*(b-a)/y;
}
void show(Z x){if(x>=10)show(x/10);cout<<int(x%10);}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=6)return 1;
    ifstream trace(argv[1],ios::binary),points(argv[3]);
    ofstream samples(argv[4],ios::binary);
    int column=stoi(argv[5]);
    assert(column==3 || column==4);
    vector<vector<pair<int,int>>> anchors(5004);
    int p,h,a,b;
    while(points>>p>>h>>a>>b){
        assert(p>=2 && p<=5003 && h>0 && h<=X && b<=a && a<=h);
        auto &v=anchors[p];
        assert(v.empty()||v.back().first<h);
        v.emplace_back(h,column==3?a:b);
    }
    assert(points.eof());
    Carry c;
    c.init(argv[2]);
    vector<int> u(X+1),w(X+1);
    auto get=[&](){
        int k;
        trace.read(reinterpret_cast<char*>(&k),4);
        assert(trace);
        return k;
    };
    assert(!get()); // no stage 3 correction
    vector<int> grid;
    for(int i=1;i<=X;i+=max(1,min(1024,i/1024)))grid.push_back(i);
    vector<int> out(grid.size());
    samples.write(reinterpret_cast<const char*>(out.data()),4*out.size());
    cout<<"3 0 0"<<endl;
    for(int q:c.primes){
        c.prepare(q);
        size_t k=0,t=0;
        auto& v=anchors[q];
        v.emplace_back(X+1,0);
        int next=get(),d=0,prev=0,at=1,oldAt=1;
        Z total=0,original=0;
        for(int m=0;m<=X/q;++m){
            int z=w[m],r=u[m];
            int end=min(X+1,(m+1)*q);
            int i=max(1,m*q);
            while(i<end){
                if(i==next){
                    original+=weight(d,oldAt,i);
                    oldAt=i;d=get();next=get();
                    assert(d>=0 && (!next || next>i));
                }
                int floor=w[i-1];
                if(v[k].first==i)floor=max(floor,v[k++].second);
                if(t<c.grid.size() && c.grid[t]==i){
                    if(q!=2)floor=max(floor,c.proposal[t]+z);
                    ++t;
                }
                int stop=min(end,v[k].first);
                if(next)stop=min(stop,next);
                if(t<c.grid.size())stop=min(stop,c.grid[t]);
                assert(stop>i);
                int add=r+d;
                // The old two profiles are monotone on this interval.
                // Thus the left floor suffices until the next event.
                for(;i<stop;++i){
                    int split=w[i]+z;
                    u[i]+=add;
                    w[i]=max({floor,u[i],split});
                    int val=w[i]-split;
                    if(val!=prev){
                        if(prev)total+=weight(prev,at,i);
                        at=i;prev=val;
                    }
                }
            }
        }
        assert(!next && k+1==v.size() && t==c.grid.size());
        original+=weight(d,oldAt,X+1);
        total+=weight(prev,at,X+1);
        c.save(w);
        for(size_t i=0;i<grid.size();++i)out[i]=w[grid[i]];
        samples.write(reinterpret_cast<const char*>(out.data()),4*out.size());
        cout<<q<<" ";show(original);cout<<" ";show(total);cout<<endl;
    }
    assert(samples && trace.peek()==EOF);
}
