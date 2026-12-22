// Integer integration of alternating path contributions. C++17.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using I = std::int64_t;
using Wide = __int128;
constexpr Wide unit = Wide(10000000000LL)*10000000000LL;
int main(int argc, char** argv) {
    const int low = argc>1 ? std::atoi(argv[1]) : 160000;
    const int high = argc>2 ? std::atoi(argv[2]) : 5000000;
    if (low<10 || high<=low || high>10000000) return 1;
    std::vector<unsigned char> prime(high+1, 1);
    for (int p=2;p*p<=high;p++) if(prime[p])
        for(int i=p*p;i<=high;i+=p) prime[i]=0;
    I rows=0, pairs=0;
    Wide sum=0;
    for (int residue : {1,5}) {
        std::vector<I> primes;
        for (int p=low+1;p<=high;p++)
            if (prime[p] && p%6==residue) primes.push_back(p);
        for (auto it=primes.begin();it!=primes.end();++it) {
            I p=*it;
            for (auto jt=it+1;jt!=primes.end();++jt) {
                I w=*jt, gap=w-p, q=w+gap;
                if(q>high || q>=3*p) break;
                if(!prime[q]) continue;
                ++rows;
                Wide bottom=(unit+6*p*w-1)/(6*p*w);
                int sign=1;
                for (I a=w,b=q;;a=b,b+=gap) {
                    Wide top=unit/(2*a*b);
                    if(top<=bottom) break;
                    if(sign==-1 && a==q) ++pairs;
                    sum+=sign*(top-bottom);
                    if(b+gap>high || !prime[b+gap]) break;
                    sign=-sign;
                }
            }
        }
    }
    if(sum<0 || sum>=Wide(1)<<62) return 2;
    std::cout << rows << " " << pairs << " " << I(sum) << "\n";
}
