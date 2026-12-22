// Exhaustive upper certificate at k=12, the first case of the original bound.
// Enumerate holes in increasing order. For each step d and residue, record
// the last hit (initially the last nonpositive member of that residue class).
#include <algorithm>
#include <cassert>
#include <iostream>

constexpr int k=12;
constexpr int n=124;
constexpr int max_step=(n-1)/(k-1);
int last_hit[max_step+1][max_step+1];
unsigned long long visited=0;

bool search(int last, int left) {
    ++visited;
    int due=n+1;
    for(int d=1;d<=max_step;++d)
        for(int r=0;r<d;++r)
            due=std::min(due,last_hit[d][r]+k*d);
    if(due>n) return true;
    if(!left || due<=last) return false;
    // The remaining step-one gaps have length at most k.
    for(int x=std::max(last+1,n+1-left*k);x<=due;++x) {
        int saved[max_step+1];
        for(int d=1;d<=max_step;++d) {
            saved[d]=last_hit[d][x%d];
            last_hit[d][x%d]=x;
        }
        if(search(x,left-1)) return true;
        for(int d=1;d<=max_step;++d) last_hit[d][x%d]=saved[d];
    }
    return false;
}

int main() {
    for(int d=1;d<=max_step;++d)
        for(int r=1;r<d;++r) last_hit[d][r]=r-d;
    bool possible=search(0,k-1);
    std::cout<<"W(12) <= 124: "<<std::boolalpha<<!possible
             <<", nodes "<<visited<<'\n';
    return possible ? 1 : 0;
}
