// Count upper bounds on exposed widths. Only rows near the new prime cutoff.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using I=std::int64_t;
using W=__int128;
constexpr W U=W(10000000000LL)*10000000000LL;
constexpr int steps=18;
struct Band { W first[steps+1]={},second[steps+1]={}; };
int main(int argc,char**argv){
    if(argc!=5)return 1;
    const int P=std::stoi(argv[1]),L=std::stoi(argv[2]),B=std::stoi(argv[3]),step=std::stoi(argv[4]);
    if(P<3||L<=P||B<=L||B>14000000||step<1||step>B)return 2;
    const int Y=L+steps*step;
    std::vector<unsigned char> prime(B+1,1);
    for(int i=2;i*i<=B;++i)if(prime[i])
        for(int j=i*i;j<=B;j+=i)prime[j]=0;
    std::vector<int> ps;
    for(int i=L+1;i<=B;++i) if(prime[i]) ps.push_back(i);
    std::vector<unsigned char> taken(B+1);
    std::vector<std::pair<int,int>> types;
    int k,a;
    while(std::cin>>k>>a){
        if(k<1||k>12||a<1||a>257||!(a%2))return 3;
        types.emplace_back(k,a);
        I h=I(a)<<k;
        for(I r=P+1;r*h<2*B;++r) if(prime[r]) taken[r*h/2]=1;
    }
    auto large=[&](I x){return x>L&&x<=B&&prime[x];};
    for(auto [b,c]:types){
        I h=I(c)<<b;
        Band bins[2][2];
        for(I r=P+1;h*r<2*B;++r) if(prime[r]){
            I s=r*h;
            // For h>32, only the second prime matters. For r>L and
            // h>=33, p>s/4 in sums and p>2s/3 in differences.
            I stop=(r>L && r<=Y && h<=32)? B:Y;
            for(int d:{0,1}){
                I lo=d?2*s/3+1:std::max(s/4+1,s-B);
                I hi=std::min(stop,d?std::min((3*s-1)/2,B-s):(s-1)/2);
                if(lo>hi)continue;
                auto it=std::lower_bound(ps.begin(),ps.end(),lo);
                for(;it!=ps.end()&&*it<=hi;++it){
                    I p=*it,q=d?s+p:s-p;
                    if(!prime[q])continue;
                    if(d && (taken[(p+q)/2] || large(s-p) ||
                        (h==2&&r>L&&(large(2*p-r)||large(2*q-r)))))continue;
                    W width=U/(q*std::max(p,s))-(U+3*s*p-1)/(3*s*p);
                    if(width<=0)continue;
                    auto& bin=bins[d][r>L];
                    I first=r>L?std::min(r,p):p;
                    I second=r>L?std::min(q,std::max(r,p)):q;
                    if(first<=Y)bin.first[(first-L+step-1)/step]+=width;
                    if(second<=Y)bin.second[(second-L+step-1)/step]+=width;
                }
            }
        }
        for(int d:{0,1})for(int j:{0,1}){
            std::cout<<b<<" "<<c<<" "<<d<<" "<<j;
            for(auto& arr:{bins[d][j].first,bins[d][j].second})
                for(int i=1;i<=steps;i++){
                    if(arr[i]>=(W(1)<<62))return 4;
                    std::cout<<" "<<I(arr[i]);
                }
            std::cout<<"\n";
        }
    }
}
