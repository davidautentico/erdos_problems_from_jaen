// Alternate quadrature using the monotonicity of the expected set size.
#define main sampler_entry
#include "sample.cpp"
#undef main

int main(int argc,char **argv) {
    if(argc!=6) return 1;
    int n=std::atoi(argv[1]), grid=std::atoi(argv[2]), sweeps=std::atoi(argv[3]);
    int seed=std::atoi(argv[4]), mode=std::atoi(argv[5]);
    if(n<3 || grid<1 || sweeps<1 || seed<1 || (mode!=0 && mode!=1)) return 1;
    Chain chain(n,seed,mode);
    int last=int(std::ceil(grid*std::log(100.*n)));
    double lower=0,upper=0,g=0;
    for(int j=0;j<=last;++j) {
        int i=mode ? j : last-j;
        double t=std::exp(-double(i)/grid), p=t/(1+t);
        for(int b=0;b<sweeps/4+100;++b) chain.sweep(p);
        double size=0;
        for(int s=0;s<sweeps;++s) {
            chain.sweep(p);
            size+=chain.active.size();
            if(i==0) g+=std::count(chain.defects.begin(),chain.defects.end(),1);
        }
        if(i>0) lower+=size;
        if(i<last) upper+=size;
    }
    lower/=double(grid)*sweeps;
    upper/=double(grid)*sweeps;
    upper+=n*std::exp(-double(last)/grid);
    std::cout<<std::setprecision(9)<<n<<" "<<grid<<" "<<sweeps<<" "<<seed<<" "<<mode
             <<" "<<lower/std::log(2.)<<" "<<upper/std::log(2.)<<" "<<g/(3.*sweeps)<<std::endl;
}
