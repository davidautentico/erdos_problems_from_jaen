// Fixed-seed heat bath estimates for sets without three-term progressions.
// No claim of rapid mixing. Two initial conditions help diagnose bias.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>

struct Chain {
    int n;
    std::mt19937_64 rng;
    std::vector<int> defects, index, active;
    Chain(int n, int seed, bool structured) :
        n(n), rng(seed), defects(n), index(n,-1) {
        if(structured) {
            // Integers with only digits zero and one in base three.
            for(int i=0;i<n;++i) {
                int x=i;
                while(x && x%3!=2) x/=3;
                if(!x) toggle(i);
            }
        }
    }

    void toggle(int i) {
        assert(!defects[i]);
        int sign = index[i]<0 ? 1 : -1;
        if(sign==-1) {
            index[active.back()]=index[i];
            active[index[i]]=active.back();
            active.pop_back();
            index[i]=-1;
        }
        // Each unordered pair present contributes once per possible third point.
        for(int j:active) {
            int a=2*i-j, b=2*j-i;
            if(0<=a && a<n) defects[a]+=sign;
            if(0<=b && b<n) defects[b]+=sign;
            if((i+j)%2==0) defects[(i+j)/2]+=sign;
        }
        if(sign==1) {
            index[i]=active.size();
            active.push_back(i);
        }
    }

    void sweep(double probability) {
        std::uniform_int_distribution<int> site(0,n-1);
        std::bernoulli_distribution include(probability);
        for(int j=0;j<n;++j) {
            int i=site(rng);
            if(!defects[i] && include(rng)!=(index[i]>=0)) toggle(i);
        }
    }
};

int main(int argc,char **argv) {
    if(argc!=6) return 1;
    int n=std::atoi(argv[1]), grid=std::atoi(argv[2]), sweeps=std::atoi(argv[3]);
    int seed=std::atoi(argv[4]), mode=std::atoi(argv[5]);
    if(n<3 || grid<2 || grid%2 || sweeps<1 || seed<1 || (mode!=0 && mode!=1)) return 1;
    Chain chain(n,seed,mode);
    double logF=0, g=0, mean=0;
    for(int j=0;j<=grid;++j) {
        int i=mode ? grid-j : j;
        double t=double(i)/grid;
        double p=t/(1+t);
        for(int b=0;b<sweeps/4+100;++b) chain.sweep(p);
        double avail=0;
        for(int s=0;s<sweeps;++s) {
            chain.sweep(p);
            avail+=std::count(chain.defects.begin(),chain.defects.end(),0);
            if(i==grid) {
                g+=std::count(chain.defects.begin(),chain.defects.end(),1);
                mean+=chain.active.size();
            }
        }
        // d log Z(t)/dt = E[#sites with zero defects]/(1+t).
        int weight = i==0 || i==grid ? 1 : (i%2 ? 4 : 2);
        logF+=weight*avail/(1+t);
    }
    logF/=3.0*grid*sweeps*std::log(2.);
    g/=3.0*sweeps;
    std::cout<<std::setprecision(9)<<n<<" "<<grid<<" "<<sweeps<<" "<<seed<<" "<<mode
             <<" "<<logF<<" "<<g<<" "<<mean/sweeps<<" "<<g/logF<<std::endl;
    return 0;
}
