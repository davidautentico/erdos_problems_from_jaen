// Count k-AP-free subsets by size. Positions are 0,...,n-1.
// Each prefix is visited once. A bit in forbidden means that completing
// the prefix at this position would already finish a progression.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <algorithm>
#include <string>
using Word = unsigned __int128;
Word counts[129], required[128][128];
int steps[128], k;
std::string decimal(Word a) {
    if (!a) return "0";
    std::string s;
    while(a){s.push_back('0'+a%10); a/=10;}
    std::reverse(s.begin(),s.end());
    return s;
}
void visit(int n, int next, int size, Word present, Word forbidden) {
    ++counts[size];
    Word choices = ~forbidden & (((Word)1<<n)-1) & ~(((Word)1<<next)-1);
    while(choices) {
        uint64_t low = choices;
        int i = low ? __builtin_ctzll(low) : 64+__builtin_ctzll((uint64_t)(choices>>64));
        choices &= choices-1;
        Word more = forbidden;
        for(int d=1;d<=steps[i];++d)
            if ((present & required[i][d])==required[i][d]) more |= (Word)1<<(i+d);
        visit(n,i+1,size+1,present|((Word)1<<i),more);
    }
}
int main(int argc,char** argv){
    if(argc!=4) return 1;
    k=std::atoi(argv[1]);
    int start=std::atoi(argv[2]), end=std::atoi(argv[3]);
    if(k<3 || k>127 || start<1 || start>end || end>127) return 1;
    for(int n=start;n<=end;++n){
        for(int i=0;i<n;++i){
            steps[i]=std::min(i/(k-2),n-1-i);
            for(int d=1;d<=steps[i];++d)
                for(int j=1;j<=k-2;++j) required[i][d]|=(Word)1<<(i-j*d);
        }
        std::fill(counts,counts+129,0);
        visit(n,0,0,0,0);
        std::cout<<k<<" "<<n;
        for(int i=0;i<=n && counts[i];++i) std::cout<<" "<<decimal(counts[i]);
        std::cout<<std::endl;
    }
}
