// Verify the two specified hits in each row force a hit at a third label.
// Compile with -O3 -std=c++17. Read label-conflicts.txt on standard input.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <utility>
#include <vector>

using Mask = unsigned __int128;
constexpr int length = 91;
constexpr Mask all = (Mask(1)<<length)-1;
using Pair = std::pair<int,int>;
struct Test { Mask points; int label; };
std::vector<Mask> adjacent[length];
std::uint64_t nodes = 0;

void require(bool ok) {
    if(!ok) {
        std::cerr << "invalid certificate\n";
        std::exit(1);
    }
}
int low(Mask m) {
    return std::uint64_t(m) ? __builtin_ctzll(std::uint64_t(m))
                            : 64+__builtin_ctzll(std::uint64_t(m>>64));
}
Test test(int start,int step) {
    require(start>0 && start<=length && step>0 && step<=22 && start+4*step<=length);
    Mask set=0;
    for(int k=0;k<5;++k)set|=Mask(1)<<(start+k*step-1);
    if(step%11==0) { step/=11; start/=11; }
    int s=step%11;
    return {set,11*(std::min(s,11-s)-1)+1+(start+2*step)%11};
}
bool possible(Mask red,Mask blue,Mask pending) {
    ++nodes;
    while(pending) {
        int i=low(pending);
        pending&=pending-1;
        bool is_red=red&(Mask(1)<<i);
        for(Mask e:adjacent[i]) {
            if(e&(is_red?blue:red))continue;
            Mask free=e&~(red|blue);
            if(!free)return false;
            if((free&(free-1))==0) {
                if(is_red)blue|=free;
                else red|=free;
                pending|=free;
            }
        }
    }
    Mask free=all&~(red|blue);
    if(!free)return true;
    Mask bit=free&-free;
    return possible(red|bit,blue,bit) || possible(red,blue|bit,bit);
}
int main() {
    // All unordered pairs with the six types from labels.md.
    std::set<Pair> remaining;
    for(int i=1;i<=55;++i)for(int j=i+1;j<=55;++j) {
        int s=(i-1)/11+1,t=(j-1)/11+1,delta=j-i;
        int inv=1;
        while((s*inv)%11!=1)++inv;
        auto norm=[inv](int x) {int y=x*inv%11;return std::min(y,11-y);};
        int r=norm(t), c=norm(delta);
        if((r==1 && (c==1||c==5)) || (r==2 && (c==0||c==2)) ||
           (r==5 && (c==0||c==1)))remaining.emplace(i,j);
    }
    require(remaining.size()==275);
    std::vector<Test> tests;
    for(int a=1;a<=length;++a)for(int d=1;a+4*d<=length;++d)
        tests.push_back(test(a,d));
    require(tests.size()==990);
    for(int row=0;row<275;++row) {
        int i,j,a,d,b,e;
        require(bool(std::cin>>i>>j>>a>>d>>b>>e));
        require(remaining.erase({i,j})==1);
        Test x=test(a,d),y=test(b,e);
        require(d%11 && e%11 && x.label==i && y.label==j);
        for(auto& list:adjacent)list.clear();
        for(auto z:tests)if(z.label!=i && z.label!=j)
            for(Mask m=z.points;m;m&=m-1)adjacent[low(m)].push_back(z.points);
        Mask both=x.points|y.points;
        require(!possible(both,0,both));
        if(!(x.points&y.points))require(!possible(x.points,y.points,both));
    }
    std::cin>>std::ws;
    require(std::cin.eof() && remaining.empty());
    std::cout<<"275 pairs excluded on 91 positions, nodes "<<nodes<<"\n";
}
