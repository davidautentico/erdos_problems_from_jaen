#include <cassert>
#include <cstdio>
#include <vector>
#include <cstdint>
using U = uint64_t;
constexpr U scale = 100000000000000ULL;
std::vector<U> p, mask;
U count, hits;
// Current support consists of fixed prefix and p[i..i+k).
void visit(int i,int k,U budget,U signs,U present){
    assert(i+k < (int)p.size());
    ++count;
    if(!(signs & present)){
        ++hits;
        printf("survivor %llx\n",(unsigned long long)present);
    }
    // First omission j replaces p[j] by p[i+k].
    for(int j=i+k-1;j>=i;--j){
        U next=(budget*p[j]+p[i+k]-1)/p[i+k];
        if(next<scale) break;
        visit(j+1,i+k-j,next,signs^mask[j]^mask[i+k],
              present & ~(j<61 ? U(1)<<j : U(0)));
    }
}
int main(){
    for(U n=2;n<5000;n++){
        bool prime=true;
        for(U d=2;d*d<=n;d++) if(n%d==0) prime=false;
        if(prime)p.push_back(n);
    }
    U signs=0;
    for(int i=0;i<(int)p.size();i++){
        U m=0;
        for(int j=0;j<61;j++){
            bool square=false;
            for(U a=0;a<p[j];a++) if(a*a%p[j]==p[i]%p[j]) square=true;
            if(!square)m|=U(1)<<j;
        }
        mask.push_back(m);
        if(i<61)signs^=m;
    }
    visit(0,61,10*scale,signs,(U(1)<<61)-1);
    printf("%llu visited, %llu survivors\n",(unsigned long long)count,(unsigned long long)hits);
}
