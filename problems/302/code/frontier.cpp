// Compute disjoint extensions of paid terminal ranks. C++17.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

int main(int argc, char **argv) {
    if (argc != 3) return 1;
    const int H = std::atoi(argv[1]), start = std::atoi(argv[2]);
    if (H < 6 || H > 17800000 || start < 1 || start >= H) return 1;
    std::vector<int> primes;
    std::vector<unsigned char> smooth(H+1,1);
    // Mark composites by 2 and nonsmooth integers by 0.
    for (int p=2;p<=H;++p) if (smooth[p]==1) {
        if (p<=5003) primes.push_back(p);
        for (int j=p;j<=H;j+=p) smooth[j]=p<=5003 ? 2 : 0;
    }
    std::vector<int> first(H+1,H+1), from(H+1), rank(H+1);
    auto visit = [&](auto accept) {
        for (int v=2;v*v<=H;++v) for (int u=1;u<v && v*(u+v)<=H;++u) {
            if (!smooth[u] || std::gcd(u,v)!=1) continue;
            const int c=v*(u+v);
            for (int z=c;z<=H;z+=c) if (smooth[z])
                accept(z/c*(u*v),z/v*u,z);
        }
    };
    visit([&](int a,int b,int c){
        for (int x : {a,b,c}) first[x]=std::min(first[x],c);
    });
    visit([&](int a,int b,int c){
        from[c]=std::max(from[c],std::min({first[a],first[b],first[c]}));
    });
    // A prime q that cannot cross at h separates an exact divisible copy.
    std::vector<unsigned char> jump(H+1);
    int n, f, prev=0, index=0;
    while (std::cin>>n>>f && n) {
        if (n!=++index || f<prev || f>prev+1) return 4;
        if (prev==f) for (int q : primes)
            if (q*n<=H && q>2 && 2*n<q+1) jump[q*n]=1;
        prev=f;
    }
    int t, last=0;
    while (std::cin>>t && t) {
        if (t<last || t<1) return 2;
        last=t;
        if (t<=H) ++rank[t];
    }
    if (!std::cin || !last) return 3;
    // The second input is a list of rank lower bounds by height.
    std::vector<int> anchor(H+1);
    int h0=0, r=0;
    while(std::cin>>h0>>r && h0) {
        if(h0<1 || h0>H || r<0 || r>h0) return 5;
        anchor[h0]=std::max(anchor[h0],r);
    }
    int paid=0, previous=0;
    for (int h=1;h<=H;++h) {
        paid+=rank[h];
        rank[h]=std::max({paid,rank[h-1]+jump[h],anchor[h]});
        if (from[h]>start) rank[h]=std::max(rank[h],rank[from[h]-1]+1);
        int delta=rank[h]-paid;
        if (delta!=previous) std::cout<<h<<" "<<delta<<"\n";
        previous=delta;
    }
    std::cout<<H+1<<" 0\n";
}
