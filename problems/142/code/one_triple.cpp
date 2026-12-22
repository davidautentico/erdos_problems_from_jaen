// Translation classes with no triple or exactly one triple, by span.
// Build in increasing order. The first element is fixed at zero.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <string>

using Bits = unsigned __int128;
Bits zero[120], one[120], histogram[120][120];
int limit;

std::string decimal(Bits x) {
    std::string s;
    do { s += char('0' + x%10); x/=10; } while(x);
    std::reverse(s.begin(),s.end());
    return s;
}

// Past points at distances d are encoded by bit d. Future points at
// distances d are marked in once/twice when >=1 or >=2 triples would end there.
void extend(int span, Bits past, Bits once, Bits twice, int step) {
    if(step) {
        ++one[span];
        ++histogram[span][step];
    } else ++zero[span];
    Bits choices = ((Bits(1) << (limit-span))-2) & ~(step ? once : twice);
    while(choices) {
        unsigned long long low = choices;
        int gap = low ? __builtin_ctzll(low) : 64+__builtin_ctzll((unsigned long long)(choices>>64));
        choices &= choices-1;
        int next_step=step;
        if(!step && ((once>>gap)&1)) {
            // Centre at distance h behind the current last point.
            for(int h=0;gap+2*h<=span;++h) {
                if(((past>>h)&1) && ((past>>(gap+2*h))&1)) {
                    next_step=gap+h;
                    break;
                }
            }
            if(!next_step) std::abort();
        }
        Bits extra = past<<gap;
        Bits old = once>>gap;
        extend(span+gap,extra|1,old|extra,(twice>>gap)|(old&extra),next_step);
    }
}
int main(int argc,char **argv) {
    if(argc!=2) return 1;
    limit=std::atoi(argv[1]);
    if(limit<1 || limit>120) return 1;
    extend(0,1,0,0,0);
    Bits f=1,g=0,df=0,dg=0;
    for(int s=0;s<limit;s++) {
        df+=zero[s]; dg+=one[s]; f+=df; g+=dg;
        std::cout<<s+1<<" "<<decimal(f)<<" "<<decimal(g);
        for(int d=1;2*d<=s;d++) std::cout<<" "<<decimal(histogram[s][d]);
        std::cout<<std::endl;
    }
}
