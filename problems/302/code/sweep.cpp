// Sweep public ranks. Optionally add reverse prices from a separate pass.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Z=__int128;
const Z G=Z(1000000000000LL)*1000000000000LL;
void show(Z x){if(x>=10)show(x/10);cout<<int(x%10);}
Z weight(int v,int a,int b){
    Z x=G*v,y=Z(a)*b;
    return x/y*(b-a)+(x%y)*(b-a)/y;
}
const int X=63000000,M=17800000;

#include "joint_rank.hpp"

int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    ios::sync_with_stdio(false);cin.tie(nullptr);
    bool record=argc==9 && string(argv[8])=="trace";
    if(argc!=3 && argc!=5 && argc!=6 && argc!=9 && argc!=7 && argc!=8)return 1;
    JointRank<> single,joint;
    JointRank<Carry> carry;
    if(argc==7 || argc==9){
        carry.load(argv[5],true);
        carry.bands.init(argv[6],argc==9 && !record);
        if(record){
            carry.trace.open(argv[7],ios::binary);
            assert(carry.trace);
        }
    }else if(argc>=6){
        single.load(argv[5],argc==8);
        if(argc==8){
            single.bands.load(argv[6]);
            joint.bands.load(argv[7]);
            auto& g=single.bands.grid;
            g.insert(g.end(),joint.bands.grid.begin(),joint.bands.grid.end());
            sort(g.begin(),g.end());
            g.erase(unique(g.begin(),g.end()),g.end());
            joint.bands.grid=g;
            for(auto* b:{&single.bands,&joint.bands}){
                b->prefix.resize(g.size());
                b->proposal.resize(g.size());
            }
        }
        joint.load(argv[5],true);
    }
    ifstream add(argv[1]);
    ofstream samples(argv[2],ios::binary);
    int ap=0,ah=0,av=0;
    if(add) add>>ap>>ah>>av;
    vector<int> last(X+1),old(X+1),up(X+1),extra(X+1),terminal(M+1);
    int h,r;
    while(cin>>h>>r&&h)terminal.at(h)=r;
    for(int p=2;p<=X;++p)if(!last[p])
        for(int i=p;i<=X;i+=p)last[i]=p;
    vector<uint16_t> active(X+1,65535);
    // Stage at which a height first becomes the maximum of some edge.
    for(int v=2;v*v<=X;++v)for(int u=1;u<v && v*(u+v)<=X;++u){
        int c=v*(u+v);
        if(last[u]>5003 || last[c]>5003 || gcd(u,v)!=1)continue;
        for(int i=c;i<=X;i+=c){
            int stage=max(last[u],last[i]);
            if(stage<active[i])active[i]=stage;
        }
    }
    last.clear();last.shrink_to_fit();
    vector<uint16_t> jump;
    ifstream events;
    vector<int> exact(1782);
    if(argc>=5){
        events.open(argv[3]);
        ifstream file(argv[4]);
        jump.assign(X+1,65535);
        for(int i=1;i<=1781;++i){
            int h,f;file>>h>>f;assert(file && h==i);
            exact[i]=i-f;
            for(int p=max(3,2*i);p<=5003;++p){
                // Test primality directly here since the large sieve was freed.
                bool prime=true;
                for(int d=2;d*d<=p;++d)if(p%d==0){prime=false;break;}
                if(!prime)continue;
                if(exact[i]>exact[i-1])jump[i*p]=p;
                else active[i*p]=65535;
            }
        }
    }
    int q,n;
    vector<int> base(X+1);
    while(cin>>q>>n&&q){
        vector<int>b(n);for(int& x:b)cin>>x;
        int l,v;
        while(cin>>l>>r>>v&&l)fill(extra.begin()+l,extra.begin()+r,v);
        vector<int> changes;
        if(argc>=5){
            int stage,count;
            events>>stage>>count;
            assert(events && q==stage);
            changes.resize(count);
            for(auto& x:changes)events>>x;
            sort(changes.begin(),changes.end(),[](int a,int b){return abs(a)<abs(b);});
            changes.push_back(X+1);
        }
        int j=1;
        size_t pos=0;
        int gain=0;
        for(int m=0;m<=X/q;++m){
            int o=old[m],z=base[m];
            for(int i=max(1,m*q),end=min(X+1,(m+1)*q);i<end;++i){
                old[i]+=extra[i]+o;
                while(j<n&&b[j]<=i)++j;
                int a=max({old[i],j-1,up[i]+z,base[i-1]});
                if(q==5003 && i<=M)a=max(a,terminal[i]);
                if(ap==q && ah==i){
                    a=max(a,av);
                    if(!(add>>ap>>ah>>av))ap=0;
                }
                if(argc>=5){
                    while(abs(changes[pos])==i)gain+=changes[pos++]>0?1:-1;
                    assert(gain>=0);
                    a=max({a,up[i]+z+gain,base[i-1]+(jump[i]<=q)});
                    if(i<=1781 && i<=q && q>=5)a=max(a,exact[i]);
                }
                base[i]=a;
                extra[i]=0;
            }
        }
        for(int i=X;i>1;--i)base[i-1]=max(base[i-1],base[i]-(active[i]<=max(q,3)));
        int prev=0,at=1;
        Z total=0;
        for(int m=0;m<=X/q;++m){
            int z=base[m];
            for(int i=max(1,m*q),end=min(X+1,(m+1)*q);i<end;++i){
                int split=up[i]+z;
                base[i]=max({base[i],split,base[i-1]});
                int change=base[i]-split;
                if(change!=prev){
                    if(prev)total+=weight(prev,at,i);
                    prev=change;at=i;
                }
            }
        }
        total+=weight(prev,at,X+1);
        for(int i=1;i<=X;i+=max(1,min(1024,i/1024)))
            samples.write(reinterpret_cast<char*>(&base[i]),4);
        cout<<q<<" ";show(total);
        if(argc==7 || argc==9){
            carry.step(q,base);
            if(argc==9 && !record && q==719){
                ofstream out(argv[7]);
                for(int h:carry.bands.original)out<<h<<" "<<carry.rank[h]<<"\n";
                assert(out);
                ofstream gap(argv[8]);
                int best=0;
                for(int h=1;h<271943;++h)if(carry.bands.gaps[h]>best){
                    best=carry.bands.gaps[h];
                    gap<<h<<" "<<best<<"\n";
                }
                gap<<271943<<" "<<best<<"\n";
                assert(gap);
                cout<<endl;
                return 0;
            }
        }
        else if(argc>=6){
            single.step(q,base);
            joint.step(q,base);
        }
        cout<<endl;
        swap(base,up);
    }
    assert(cin && q==0 && !ap && samples);
}
