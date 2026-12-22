// Feed joint cover costs into the descending prime-stage recurrence.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Row=vector<int>;
struct Arc{int dest;Row cost;};
void readrow(ifstream& in,Row& a){
    in.read(reinterpret_cast<char*>(a.data()),4*a.size());
    assert(in);
}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=5)return 1;
    ifstream samples(argv[1],ios::binary),old(argv[2],ios::binary),file(argv[3]),blocks(argv[4],ios::binary);
    Row grid,ps{3,2},exact(1782);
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
    int n=grid.size(),st=ps.size();
    vector<vector<Arc>> arcs(st);
    int l,r;
    while(blocks.read(reinterpret_cast<char*>(&l),4)){
        blocks.read(reinterpret_cast<char*>(&r),4);
        assert(blocks && l>=2 && l<=r && r<st);
        arcs[r].push_back({l-1,Row(n)});
        readrow(blocks,arcs[r].back().cost);
    }
    vector<Row> joint(st,Row(n));
    Row a(n),b(n),single(n);
    long long saving=0,jointwins=0,all=0;
    for(int j=st-1;j>=1;--j){
        samples.seekg(4LL*n*j);old.seekg(4LL*n*j);
        readrow(samples,a);readrow(old,b);
        int p=ps[j],last=0,prior=0;
        for(auto& arc:arcs[j])if(arc.dest==j-1)
            for(int i=0;i<n;++i)b[i]=min(b[i],arc.cost[i]);
        for(int i=0;i<n;++i){
            int h=grid[i];
            if(p>=5 && h<p*(p+1)/2 && h/p<=1781)b[i]=exact[h/p];
            last=max({last,a[i],joint[j][i]});
            prior=max({prior,a[i],single[i]});
            assert(last>=prior);
            if(last>a[i]){
                cout<<p<<" "<<h<<" "<<last<<" "<<prior<<"\n";
                ++all;
            }
            if(last>prior){++jointwins;saving+=last-prior;}
            if(j==1)continue;
            single[i]=prior-b[i];
            joint[j-1][i]=max(joint[j-1][i],last-b[i]);
            for(auto& arc:arcs[j])if(arc.dest<j-1)
                joint[arc.dest][i]=max(joint[arc.dest][i],last-arc.cost[i]);
        }
    }
    cerr<<"improved samples "<<all<<" joint only "<<jointwins<<" total difference "<<saving<<endl;
}
