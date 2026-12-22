// Simultaneous sum and difference scan. C++17.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using I=std::int64_t;
using W=__int128;
constexpr W unit=W(10000000000LL)*10000000000LL;
struct Bin { I count=0; W width=0; };
struct Pattern { int k,a,h; Bin data[2][2]; };
int main(int argc,char** argv){
    if(argc!=4) return 1;
    const int P=std::stoi(argv[1]),L=std::stoi(argv[2]),B=std::stoi(argv[3]);
    if(P<3 || L<=P || B<=L || B>14000000) return 1;
    std::vector<unsigned char> prime(B+1,1);
    prime[0]=prime[1]=0;
    for(int i=2;i*i<=B;++i) if(prime[i])
        for(int j=i*i;j<=B;j+=i) prime[j]=0;
    std::vector<int> ps;
    for(int p=L+1;p<=B;++p) if(prime[p]) ps.push_back(p);
    std::vector<Pattern> types(1);
    std::vector<std::uint16_t> which(B+1);
    int k,a;
    while(std::cin>>k>>a){
        if(k<1 || k>12 || a<1 || a>std::min(P,257) || !(a%2)) return 2;
        const int h=(1<<k)*a;
        if(types.size()>=65536) return 3;
        for(I r=P+1;r*h<2*B;++r) if(prime[r]){
            if(which[r*h/2]) return 4;
            which[r*h/2]=types.size();
        }
        types.push_back({k,a,h,{}});
    }
    auto candidate=[&](I x){return x>L && x<=B && prime[x];};
    auto add=[&](int idx,int diff,I p,I q,I s){
        auto& pattern=types[idx];
        I r=s/pattern.h;
        if(diff && (candidate(s-p) ||
            (pattern.h==2 && r>L && (candidate(2*p-r) || candidate(2*q-r))))) return;
        W top=unit/(std::max(s,p)*q), bottom=(unit+3*s*p-1)/(3*s*p);
        if(top<=bottom) return;
        auto& bin=pattern.data[diff][r>L];
        ++bin.count;
        bin.width+=top-bottom;
    };
    for(auto jt=ps.begin();jt!=ps.end();++jt){
        I q=*jt;
        auto it=std::upper_bound(ps.begin(),jt,q/3);
        for(;it!=jt;++it){
            I p=*it;
            auto id=which[(p+q)/2];
            if(id){
                if(types[id].h!=2) add(id,0,p,q,p+q);
            }else if(5*p<3*q && 2*q<5*p){
                auto di=which[(q-p)/2];
                if(di) add(di,1,p,q,q-p);
            }
        }
    }
    for(size_t i=1;i<types.size();++i){
        auto& t=types[i];
        for(int d:{0,1}) for(int j:{0,1}){
            auto& x=t.data[d][j];
            if(x.width>(W(1)<<62)) return 5;
            std::cout<<t.k<<" "<<t.a<<" "<<d<<" "<<j<<" "<<x.count<<" "<<I(x.width)<<"\n";
        }
    }
}
