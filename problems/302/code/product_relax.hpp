// Lower prices for comparison only. Insert all blocks in the first
// crossing interval, including singletons. Costs are not witnesses.
void relax(vector<vector<Arc>>& arcs,const Row& ps,const Row& grid,const Row& exact){
    Row seen(720*720);
    for(int l=2;ps[l]<=719;++l){
        int P=ps[l];
        int n=lower_bound(grid.begin(),grid.end(),P*P)-grid.begin();
        vector<Row> price(ps.size());
        for(int r=l;ps[r]<=719 && ps[r]*(ps[r]+1)<2*P*P;++r)
            price[r].assign(n,63000001);
        for(int i=0;i<n;++i){
            int h=grid[i],cost=0;
            Row touched;
            for(int j=l;ps[j]<=719 && ps[j]*(ps[j]+1)<=2*h;++j){
                int p=ps[j],m=h/p;
                int extra=0;
                for(int v=p/2+1;v<=m;++v)if(!seen[v*(p-v)])++extra;
                // Either reserve this layer for its internal triples,
                // or add its distinct products and small triples.
                int bound=exact[p-m-1]+extra;
                if(bound>exact[m]){
                    cost+=bound;
                    for(int v=p/2+1;v<=m;++v){
                        int x=v*(p-v);
                        if(!seen[x]){seen[x]=1;touched.push_back(x);}
                    }
                }else cost+=exact[m];
                price[j][i]=cost;
            }
            for(int x:touched)seen[x]=0;
        }
        for(int r=l;!price[r].empty();++r)
            arcs[r].push_back({l-1,std::move(price[r])});
    }
}
