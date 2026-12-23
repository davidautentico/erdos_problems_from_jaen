// Independent increasing-stage check of every reverse inequality.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
#include <map>
using namespace std;
using List=vector<int>;
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=11 && argc!=12)return 1;
    List primes{3,2},h,t{0};
    for(int q=5;q<=5003;++q){
        bool prime=true;
        for(int p:primes)if(q%p==0)prime=false;
        if(prime)primes.push_back(q);
    }
    for(int x=1;x<=63000000;x+=clamp(x/1024,1,1024))h.push_back(x);
    int n=h.size();
    assert(n==69214 && primes.size()==670);
    auto take=[&](ifstream& file){
        List v(n);
        file.read(reinterpret_cast<char*>(v.data()),4*n);
        assert(file);
        return v;
    };
    ifstream ranks(argv[1],ios::binary),first(argv[2],ios::binary),table(argv[3]),blocks(argv[4],ios::binary),local(argv[10]);
    ifstream alt[5];
    for(int k=0;k<5;++k)alt[k].open(argv[k+5],ios::binary);
    int a,b,p,d,m;
    while(table>>a>>b){assert(a==int(t.size()));t.push_back(a-b);}
    assert(t.size()==1782);
    vector<map<int,int>> price(5004);
    while(local>>p>>a>>b>>d>>m)price.at(p)[a]=b-d;
    assert(local.eof());
    vector<map<int,int>> pairs(720);
    if(argc==12){
        ifstream pairfile(argv[11]);
        while(pairfile>>p>>m>>d)pairs.at(p)[m]=d;
        assert(pairfile.eof());
    }
    vector<List> U;
    for(int q:primes){
        U.push_back(take(ranks));
        assert(is_sorted(U.back().begin(),U.back().end()));
    }
    assert(ranks.peek()==EOF);
    vector<vector<pair<int,List>>> arcs(670);
    while(blocks.read(reinterpret_cast<char*>(&a),4)){
        blocks.read(reinterpret_cast<char*>(&b),4);
        assert(a>=2 && a<=b && b<670);
        arcs[b].emplace_back(a-1,take(blocks));
    }
    take(first);take(first);
    for(int j=2;j<670;++j){
        p=primes[j];
        List c=take(first);
        for(auto& f:alt){
            auto u=take(f);
            for(int i=0;i<n;++i)c[i]=min(c[i],u[i]);
        }
        for(int i=0;i<n;++i){
            if(2*h[i]<p*(p+1) && h[i]/p<=1781)c[i]=min(c[i],t[h[i]/p]);
            if(p<=719 && pairs[p].count(h[i]/p))c[i]=min(c[i],pairs[p][h[i]/p]);
            if(price[p].count(h[i]))c[i]=min(c[i],price[p][h[i]]);
        }
        for(auto& arc:arcs[j]){
            int k=arc.first;
            auto& w=arc.second;
            int tight=0,positive=0,firstTie=0,post=0,at=0;
            long long slack=0;
            for(int i=0;i<n;++i){
                int cost=k==j-1?min(c[i],w[i]):w[i];
                int diff=U[j][i]-U[k][i];
                if(diff<0 || diff>cost){
                    cerr<<"failed "<<p<<" "<<primes[k]<<" "<<h[i]<<" "<<diff<<" "<<cost<<endl;
                    return 1;
                }
                slack+=cost-diff;
                if(diff==cost){
                    ++tight;
                    if(cost){
                        ++positive;
                        if(!firstTie)firstTie=h[i];
                    }
                    int r=primes[k+1];
                    if(2*h[i]>=r*(r+1)){
                        ++post;
                        if(!at)at=h[i];
                    }
                }
            }
            cout<<p<<" "<<primes[k]<<" "<<tight<<" "<<positive<<" "<<firstTie<<" "<<post<<" "<<at<<" "<<slack<<"\n";
        }
    }
}
