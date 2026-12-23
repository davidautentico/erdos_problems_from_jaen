// Forward majorant for the next projection round. All arrays are
// indexed by the earlier grid unless explicitly marked dense.
using Wide=__int128;
struct CycleBound {
    static constexpr int X=63000000;
    static constexpr Wide G=Wide(1000000000000LL)*1000000000000LL;
    const Row &grid,&ps;
    vector<Row> base,gain,retained;
    CycleBound(const Row& heights,const Row& primes,ifstream& samples)
        :grid(heights),ps(primes),base(ps.size(),Row(grid.size())),gain(base),retained(base){
        for(auto& row:base)readrow(samples,row);
    }
    void show(Wide t){if(t>=10)show(t/10);cout<<int(t%10);}
    void close(int round,vector<Row>& reverse){
        Row dense(X/2+1),scaled(grid.size()),envelope(grid.size());
        for(size_t j=1;j<ps.size();++j){
            int p=ps[j],limit=X/p;
            size_t k=0;
            int record=0,previous=0;
            Wide mass=0;
            // Before stage j, dense[t] and scaled[i] store S_{j-1}.
            // After updating dense[t], add E_j(t) on lookup to get D_j(t).
            Row child(limit+1);
            auto take=[&](int h,int s){
                assert(k<grid.size() && grid[k]==h);
                record=max({record,retained[j][k],envelope[k],reverse[j][k]-base[j][k]-s});
                if(record>previous){
                    mass+=(G*(record-previous)+h-1)/h;
                    previous=record;
                }
                envelope[k]=retained[j][k]=record;
                scaled[k]=s;
                int value=s+record;
                assert(value>=gain[j][k] && value<500000000);
                gain[j][k]=value;
                ++k;
            };
            for(int t=1;t<=limit;++t){
                dense[t]+=child[t/p];
                if(k<grid.size() && grid[k]==t)take(t,dense[t]);
                child[t]=dense[t]+record;
            }
            while(k<grid.size()){
                int h=grid[k];
                take(h,scaled[k]+child[h/p]);
            }
            cout<<round<<" "<<p<<" "<<gain[j].back()<<" ";show(mass);cout<<"\n";
        }
    }
};
