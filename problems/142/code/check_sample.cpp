// Exhaust the allowed states and test the transition data used by sample.cpp.
#define main sampler_entry
#include "sample.cpp"
#undef main
#include <cmath>

int main() {
    for(int n=3;n<=16;++n) {
        long long f=0,g=0,ones=0;
        std::vector<long long> sizes(n+1), eligible(n+1);
        for(int mask=0;mask<(1<<n);++mask) {
            int triples=0;
            for(int d=1;2*d<n;++d)
                triples+=__builtin_popcount(mask & (mask>>d) & (mask>>(2*d)));
            g+=triples==1;
            if(triples) continue;
            ++f;
            Chain chain(n,142,false);
            int size=__builtin_popcount(mask);
            ++sizes[size];
            for(int i=0;i<n;++i) if((mask>>i)&1) chain.toggle(i);
            auto state=chain.defects;
            for(int i=0;i<n;++i) {
                int after=mask|(1<<i), defects=0;
                for(int d=1;2*d<n;++d)
                    defects+=__builtin_popcount(after & (after>>d) & (after>>(2*d)));
                assert(defects==state[i]);
                ones+=defects==1;
                if(!defects) {
                    ++eligible[size];
                    chain.toggle(i);
                    chain.toggle(i);
                    assert(chain.defects==state);
                }
            }
        }
        assert(ones==3*g);
        // Coefficient identity: sum eligible(X) t^|X| = (1+t)Z'(t).
        for(int i=0;i<n;++i)
            assert(eligible[i]==i*sizes[i]+(i+1)*sizes[i+1]);
        std::cout<<n<<" "<<f<<" "<<g<<std::endl;
    }
}
