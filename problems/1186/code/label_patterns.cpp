// Classify patterns whose five-term hit indicators are functions of their
// labels. Compile with -O3 -std=c++17. Optional argument --list gives witnesses.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>

using Mask = unsigned __int128;
Mask bit(int i) {return Mask(1)<<i;}
int low(Mask x) {
    return std::uint64_t(x) ? __builtin_ctzll(std::uint64_t(x))
                            : 64+__builtin_ctzll(std::uint64_t(x>>64));
}
int pop(Mask x) {return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
struct Test { Mask points; int label; };

struct Partition {
    Mask group[110];
    Mask active=0;
    Partition() { for(int i=0;i<110;++i) group[i]=bit(i); }
    void join(Mask positions) {
        Mask all=0;
        for(Mask x=positions; x; x&=x-1) all|=group[low(x)];
        for(Mask x=all; x; x&=x-1) group[low(x)]=all;
    }
};

struct Scan {
    int n;
    bool primary;
    std::map<Mask,Mask> found;
    std::vector<Test> ap;
    std::vector<Mask> rows[55];
    int count=0, calls=0;
    Scan(int length,bool only): n(length),primary(only) {
        for(int d=1;4*d<n;++d) {
            if(primary && d%11==0)continue;
            for(int i=1;i+4*d<=n;++i) {
                Mask edge=0;
                for(int j=0;j<5;++j) edge|=bit(i+j*d-1);
                int u=d,h=i;
                while(u%11==0){u/=11;h/=11;}
                int k=11*(std::min(u%11,11-u%11)-1)+(h+2*u)%11;
                ap.push_back({edge,k});rows[k].push_back(edge);
            }
        }
        // The empty pattern is certified by a prefix of a 177-term word.
        std::string w=
            "011011110111100010111010010000100001110100010110111101101000"
            "101110000100001001011101000101101111011010001011101001000010"
            "0001110100011110111101111000101110000100001001011101000111101";
        Mask red=0;
        for(int i=0;i<n;++i) if(w[i]=='1')red|=bit(i);
        found[0]=red;
        found[bit(55)-1]=0;
        if(primary) for(int x=0;x<1024;++x) {
            Mask color=0,m=0;
            for(int i=0;i<n;++i) if(x&(1<<(i%11))) color|=bit(i);
            for(auto t:ap) if(!(t.points&color)||!(t.points&~color)) m|=bit(t.label);
            found[m]=color;
        }
    }
    void close(Partition& p,Mask add) {
        while(add) {
            p.active|=add;
            for(;add;add&=add-1) for(Mask v:rows[low(add)])p.join(v);
            for(auto t:ap) if(!(bit(t.label)&p.active) &&
                !(t.points&~p.group[low(t.points)])) add|=bit(t.label);
        }
    }
    bool color(const Partition& p,Mask r,Mask b) {
        ++calls;
        Mask missing=0;
        int best=n+1;
        for(auto t:ap) if(!(bit(t.label)&p.active)) {
            if((t.points&r) && (t.points&b))continue;
            Mask free=t.points&~(r|b);
            if(!free)return false;
            if(pop(free)<best){best=pop(free);missing=free;}
        }
        if(!missing) {
            found[p.active]=r; // Unassigned classes may be blue.
            return true;
        }
        Mask g=p.group[low(missing)];
        return color(p,r|g,b) || color(p,r,b|g);
    }
    void search(const Partition& p,int start) {
        ++count;
        if(!found.count(p.active))color(p,p.group[0],0);
        for(int i=start;i<55;++i) if(!(p.active&bit(i))) {
            Partition t=p;
            close(t,bit(i));
            if(!((t.active^p.active)&(bit(i)-1)))search(t,i+1);
        }
    }
    void report(bool list) const {
        std::cout<<(primary?"primary ":"all ")<<n<<" "<<count<<" "<<calls<<" "<<found.size()<<std::endl;
        for(auto [m,r]:found) {
            for(auto t:ap) {
                bool hit=!(t.points&r)||!(t.points&~r);
                if(hit!=bool(m&bit(t.label)))std::abort();
            }
            if(list) {
                for(int i=0;i<n;++i)std::cout<<!!(r&bit(i));
                for(Mask v=m;v;v&=v-1)std::cout<<" "<<low(v)+1;
                std::cout<<"\n";
            }
        }
    }
};

int main(int argc,char **argv) {
    bool list=argc==2 && std::string(argv[1])=="--list";
    if(argc>1 && !list) return 2;
    for(bool primary:{true,false}) for(int n=31;n<=(primary?45:110);++n) {
        Scan s(n,primary);
        s.search(Partition(),0);
        s.report(list);
    }
}
