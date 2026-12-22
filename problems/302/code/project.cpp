// Project sampled lower ranks down across multiple prime stages.
#include <fstream>
#include <iostream>
#include <algorithm>
#include <vector>
#include <cassert>
using namespace std;
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=4)return 1;
    ifstream samples(argv[1],ios::binary),costs(argv[2],ios::binary),file(argv[3]);
    vector<int> grid,ps{3,2},exact(1782);
    for(int i=1;i<=1781;++i){
        int h,f;file>>h>>f;assert(file && h==i);
        exact[h]=h-f;
    }
    for(int i=1;i<=63000000;i+=max(1,min(1024,i/1024)))grid.push_back(i);
    for(int p=5;p<=5003;++p){
        bool prime=true;
        for(int d=2;d*d<=p;++d)if(p%d==0){prime=false;break;}
        if(prime)ps.push_back(p);
    }
    int n=grid.size();
    vector<int> a(n),b(n),carry(n);
    vector<vector<pair<int,int>>> out(ps.size());
    for(int j=int(ps.size())-1;j>=1;--j){
        samples.seekg(4LL*n*j);costs.seekg(4LL*n*j);
        samples.read(reinterpret_cast<char*>(a.data()),4*n);
        costs.read(reinterpret_cast<char*>(b.data()),4*n);
        assert(samples && costs);
        int p=ps[j],prev=0;
        for(int i=0;i<n;++i){
            if(carry[i]>max(a[i],prev)){
                out[j].emplace_back(grid[i],carry[i]);
                prev=carry[i];
            }
            if(j==1)continue; // No projection from {2,3} to {3}.
            int h=grid[i];
            if(p>=5 && h<p*(p+1)/2 && h/p<=1781)b[i]=exact[h/p];
            carry[i]=max({0,carry[i],a[i],prev})-b[i];
        }
    }
    for(int j=1;j<int(ps.size());++j)
        for(auto [h,v]:out[j])cout<<ps[j]<<" "<<h<<" "<<v<<"\n";
}
