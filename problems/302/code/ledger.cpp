// Independent replay of Koch's November greedy order, aggregated at each v.
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using Z=__int128;
constexpr Z G=Z(1000000000000LL)*1000000000000LL;
void show(Z n){if(n>=10)show(n/10); cout<<int(n%10);}
int main(int argc,char** argv){
    int L=160000,B=1000000;
    if(argc==3){L=stoi(argv[1]); B=stoi(argv[2]);}
    if(L<3||L>=B||B>1000000)return 1;
    vector<int> idx(B+1,-1),p;
    vector<bool> prime(B+1,true);
    for(int i=2;i<=B/i;++i)if(prime[i])
        for(int j=i*i;j<=B;j+=i)prime[j]=false;
    for(int i=L+1;i<=B;++i)if(prime[i]){
        idx[i]=p.size();p.push_back(i);
    }
    vector<uint64_t> seen((p.size()*(p.size()-1)/2+63)/64);
    auto bit=[](uint64_t j,int i){return j*(j-1)/2+i;};
    auto occupied=[&](uint64_t k){return (seen[k/64]>>(k%64))&1;};
    for(int j=0;j<int(p.size());++j){
        int v=p[j],prev=v<=250000?L:v<=500000?250000:500000;
        int n=0,same=0;
        Z sum=0,width=0,local=0;
        for(int i=j-1;i>=0 && 3*p[i]>v;--i){
            int u=p[i],m=(u+v)/2,k=idx[m];
            if(k<0)continue;
            auto a=bit(j,i),b=bit(j,k),c=bit(k,i);
            if(occupied(a)||occupied(b)||occupied(c))continue;
            for(auto t:{a,b,c})seen[t/64]|=uint64_t(1)<<(t%64);
            Z h=2LL*v*m,r=6LL*u*m;
            Z w=G/h-(G+r-1)/r;
            sum+=G/h; width+=w; ++n;
            if(u>prev){local+=w; ++same;}
        }
        if(n){
            cout<<v<<" "<<n<<" "<<same<<" ";show(sum);cout<<" ";
            show(width);cout<<" ";show(local);cout<<"\n";
        }
    }
}
