// Extra forward transfers using a disjoint split at several primes.
// Included from sweep.cpp after definition of X.
#include <array>
#include <map>
struct BandRank {
    struct Row {int cut,stage,l,r;array<int,3> edge;};
    struct Event {int h,id;};
    vector<Row> rows;
    vector<Event> events;
    vector<vector<int>> inc,values;
    vector<unsigned char> live;
    vector<int> grid,prefix,proposal;
    vector<int> component;
    int stage=0,largest=0;
    void load(const char* path){
        ifstream f(path);
        Row t;
        map<int,int> labels;
        for(int h=1;h<=X;h+=max(1,min(1024,h/1024)))grid.push_back(h);
        while(f>>t.cut>>t.stage>>t.l>>t.r>>t.edge[0]>>t.edge[1]>>t.edge[2]){
            assert(2<t.cut && t.cut<=t.stage && t.stage<=5003 && t.l<t.r && t.r<=X+1);
            int k=rows.size();
            for(auto& x:t.edge){
                auto it=labels.emplace(x,int(labels.size()));
                x=it.first->second;
                if(it.second)inc.emplace_back();
                inc[x].push_back(k);
            }
            rows.push_back(t);
            if(t.stage<727)grid.push_back(t.l);
            events.push_back({t.l,k+1});
            events.push_back({t.r,-k-1});
        }
        assert(f.eof() && !rows.empty());
        sort(grid.begin(),grid.end());
        grid.erase(unique(grid.begin(),grid.end()),grid.end());
        live.resize(rows.size());
        prefix.resize(grid.size());
        proposal.resize(grid.size());
        sort(events.begin(),events.end(),[](Event a,Event b){
            return a.h!=b.h?a.h<b.h:a.id<b.id;
        });
    }
    void visit(int i){
        component.push_back(i);
        live[i]=2;
        for(int x:rows[i].edge)for(int j:inc[x])if(live[j]==1)visit(j);
    }
    int cover(unsigned long long mask){
        if(!mask)return 0;
        int i=__builtin_ctzll(mask);
        int best=__builtin_popcountll(mask);
        for(int x:rows[component[i]].edge){
            auto next=mask;
            for(auto m=mask;m;m&=m-1){
                int k=__builtin_ctzll(m);
                auto& e=rows[component[k]].edge;
                if(e[0]==x||e[1]==x||e[2]==x)next^=1ULL<<k;
            }
            best=min(best,1+cover(next));
        }
        return best;
    }
    // Compute the change in the minimum when an edge enters or leaves.
    int change(int i,int sign){
        assert(live[i]==(sign<0));
        bool neighbor=false;
        for(int x:rows[i].edge)for(int k:inc[x])if(k!=i && live[k])neighbor=true;
        if(!neighbor){live[i]=(sign>0);return sign;}
        component.clear();
        visit(i);
        int n=component.size();
        largest=max(largest,n);
        assert(n<64);
        int d=cover((1ULL<<n)-1)-cover((1ULL<<n)-2);
        for(int k:component)live[k]=1;
        live[i]=(sign>0);
        return sign*d;
    }
    void prepare(int q){
        stage=q;
        if(q>=727||q==3)return;
        fill(proposal.begin(),proposal.end(),0);
        if(q==2)return;
        for(int p=2;p<q;++p)if(p<int(values.size())&&!values[p].empty()){
            int m=0;
            size_t pos=0;
            auto& prev=values[p];
            for(auto ev:events){
                int k=abs(ev.id)-1;
                auto& row=rows[k];
                if(row.stage>q || row.cut<=p)continue;
                while(pos<grid.size() && grid[pos]<ev.h){
                    proposal[pos]=max(proposal[pos],prev[pos]+m);
                    ++pos;
                }
                m+=change(k,ev.id>0?1:-1);
            }
            assert(m==0);
        }
        for(size_t i=0;i<grid.size();++i)proposal[i]+=prefix[i];
    }
    void save(const vector<int>& rank){
        int q=stage;
        if(q>=727||q==3)return;
        values.resize(q+1);
        for(size_t i=0;i<grid.size();++i){
            if(q>2)prefix[i]+=rank[grid[i]/q];
            values[q].push_back(rank[grid[i]]-prefix[i]);
        }
        if(q==719)cerr<<"largest component "<<largest<<endl;
    }
};
