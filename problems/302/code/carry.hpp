// Sweep changes of the crossing cover number in order of arrival.
// All cut intervals are half-open in the ordered list of base primes.
struct Carry : BandRank {
    struct Update {int h,l,r,d;};
    vector<vector<Update>> updates;
    vector<int> primes,idx,seen;
    int tick=0;
    vector<vector<int>> score;
    // The prospective edge i is present. Discover its component among
    // earlier rows. Split the box on any partially eligible neighbour.
    void box(int i,int h,int end,int lo,int hi){
        ++tick;
        component.clear();
        component.push_back(i);
        seen[i]=tick;
        for(size_t a=0;a<component.size();++a){
            for(int x:rows[component[a]].edge)for(int j:inc[x]){
                if(j>=i || seen[j]==tick)continue;
                auto &e=rows[j];
                int c=idx[e.cut];
                if(e.l>=end || e.r<=h || c<=lo)continue;
                if(e.l>h || e.r<end){
                    int t=e.l>h?e.l:e.r;
                    box(i,h,t,lo,hi);
                    box(i,t,end,lo,hi);
                    return;
                }
                if(c<hi){
                    box(i,h,end,lo,c);
                    box(i,h,end,c,hi);
                    return;
                }
                component.push_back(j);
                seen[j]=tick;
            }
        }
        int n=component.size();
        largest=max(largest,n);
        assert(n<64);
        if(n==1 || cover((1ULL<<n)-1)>cover((1ULL<<n)-2)){
            auto &u=updates[rows[i].stage];
            u.push_back({h,lo,hi,1});
            u.push_back({end,lo,hi,-1});
        }
    }
    vector<int> original;
    vector<int> gaps;
    void init(const char* path,bool audit=false){
        load(path);
        idx.resize(5004,-1);
        for(int p=2;p<=5003;++p){
            bool ok=p!=3;
            for(int k=2;k*k<=p;++k)if(p%k==0)ok=false;
            if(ok){idx[p]=primes.size();primes.push_back(p);}
        }
        updates.resize(5004);
        seen.resize(rows.size());
        for(int i=0;i<int(rows.size());++i){
            auto e=rows[i];
            assert(!i || rows[i-1].stage<=e.stage);
            assert(idx[e.cut]>0 && idx[e.stage]>0);
            box(i,e.l,e.r,0,idx[e.cut]);
        }
        cerr<<"boxes "<<tick<<" largest "<<largest<<" grid "<<grid.size()<<endl;
        if(audit){
            original=grid;
            for(int i=1;i<=271942;++i)grid.push_back(i);
            sort(grid.begin(),grid.end());
            grid.erase(unique(grid.begin(),grid.end()),grid.end());
            prefix.resize(grid.size());
            proposal.resize(grid.size());
            gaps.resize(271943);
        }
        score.assign(grid.size(),vector<int>(audit?idx[719]+1:primes.size()));
    }
    void prepare(int q){
        stage=q;
        int n=idx[q];
        assert(n>=0);
        auto &u=updates[q];
        sort(u.begin(),u.end(),[](Update a,Update b){return a.h<b.h;});
        vector<int> delta(n+1);
        size_t k=0;
        for(size_t a=0;a<grid.size();++a){
            while(k<u.size() && u[k].h<=grid[a]){
                auto e=u[k++];
                delta[e.l]+=e.d;
                delta[e.r]-=e.d;
            }
            int sum=0,best=0;
            auto &v=score[a];
            for(int b=0;b<n;++b){
                sum+=delta[b];
                v[b]+=sum;
                best=max(best,v[b]);
            }
            proposal[a]=prefix[a]+best;
        }
    }
    void save(const vector<int>& rank){
        for(size_t a=0;a<grid.size();++a){
            if(stage>2)prefix[a]+=rank[grid[a]/stage];
            score[a][idx[stage]]=rank[grid[a]]-prefix[a];
        }
    }
};
