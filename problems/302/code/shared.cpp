// Search for joint upper prices. The separate checker verifies the output.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <random>
#include <vector>
using namespace std;
using Edge=array<int,3>;
using Row=vector<int>;
mt19937 rng(302);
struct Walk{
    vector<Edge> e;
    vector<Row> inc;
    Row chosen,bad,where,degree,stamp,active,index;
    void change(int x,bool add){
        if(add){
            index[x]=active.size();active.push_back(x);
        }else{
            int i=index[x];
            active[i]=active.back();index[active[i]]=i;active.pop_back();
        }
        chosen[x]=add;
        for(int i:inc[x]){
            if(add && !degree[i]){
                bad[where[i]]=bad.back();where[bad.back()]=where[i];bad.pop_back();
            }
            degree[i]+=add?1:-1;
            if(!degree[i]){where[i]=bad.size();bad.push_back(i);}
        }
    }
    Row solve(int n,int budget,int goal){
        chosen.assign(n+1,0);stamp.assign(n+1,0);index.resize(n+1);
        inc.resize(n+1);degree.resize(e.size());
        for(int i=0;i<int(e.size());++i){
            for(int x:e[i])if(x)inc[x].push_back(i);
            bad.push_back(i);where.push_back(i);
        }
        Row best;
        int target=goal;
        for(int step=1;step<=goal+budget;++step){
            if(bad.empty()){
                best=active;target=active.size()-1;
            }
            if(int(active.size())>target){
                int y=0,loss=100000;
                int trials=min(int(active.size()),32);
                int start=rng()%active.size();
                for(int j=0;j<trials;++j){
                    int x=active[(start+j)%active.size()],s=0;
                    for(int i:inc[x])if(degree[i]==1)++s;
                    if(s<loss || (s==loss && stamp[x]<stamp[y])){y=x;loss=s;}
                }
                change(y,false);stamp[y]=step;
            }
            if(bad.empty())continue;
            auto edge=e[bad[rng()%bad.size()]];
            int y=0,win=-1;
            for(int x:edge)if(x){
                int s=0;
                for(int i:inc[x])if(degree[i]==0)++s;
                if(s>win || (s==win && stamp[x]<stamp[y])){y=x;win=s;}
            }
            if(rng()%5==0)y=edge[rng()%(edge[2]?3:2)];
            change(y,true);stamp[y]=step;
        }
        return best;
    }
};
int main(int argc,char**argv){
    if(argc!=4)return 1;
    ifstream samples(argv[1],ios::binary),table(argv[2]);
    int budget=stoi(argv[3]);
    Row ps{3,2},g,t{0};
    for(int p=5;p<=719;++p){
        bool prime=true;for(int q:ps)if(p%q==0)prime=false;
        if(prime)ps.push_back(p);
    }
    for(int h=1;h<=63000000;h+=clamp(h/1024,1,1024))g.push_back(h);
    int h,b;
    while(table>>h>>b)t.push_back(h-b);
    vector<Row> u(ps.size(),Row(g.size()));
    for(auto& row:u)samples.read(reinterpret_cast<char*>(row.data()),4*g.size());
    assert(samples);
    vector<Edge> triples;
    for(int x=1;x<=719;++x)for(int y=x+1;y<2*x;++y)
        if(x*y%(y-x)==0 && x*y/(y-x)<=719)triples.push_back({x,y,x*y/(y-x)});
    vector<int> freq(720*720);
    int tests=0,wins=0;
    for(int i=0;g[i]<719*719;++i){
        int h=g[i];
        for(int j=2;j<int(ps.size());++j){
            if(ps[j]*ps[j]<=h)continue;
            if(ps[j]*(ps[j]+1)>2*h)break;
            int lower=0,saved=0;
            Row touched;
            for(int k=j;k<int(ps.size()) && ps[k]*(ps[k]+1)<=2*h;++k){
                int p=ps[k],m=h/p;
                lower+=t[p-m-1];
                for(int v=p/2+1;v<=m;++v){
                    int x=v*(p-v);
                    if(!freq[x]++){++lower;touched.push_back(x);}
                    else ++saved;
                }
                int delta=u[k][i]-u[j-1][i];
                if(!saved || lower>=delta)continue;
                ++tests;
                Walk walk;
                Row names{0};
                map<int,int> shared;
                for(int l=j;l<=k;++l){
                    int q=ps[l],a=h/q,base=names.size()-1;
                    for(int z=1;z<=a;++z)names.push_back(q*z);
                    for(auto e:triples)if(e[2]<=a)
                        walk.e.push_back({base+e[0],base+e[1],base+e[2]});
                    for(int v=q/2+1;v<=a;++v){
                        int x=v*(q-v),w=0;
                        if(freq[x]>1){
                            if(!shared.count(x)){shared[x]=names.size();names.push_back(x);}
                            w=shared[x];
                        }
                        walk.e.push_back({base+v,base+q-v,w});
                    }
                }
                auto cover=walk.solve(names.size()-1,budget,delta-1);
                if(cover.empty() || int(cover.size())>=delta)continue;
                Row out;bool used=false;
                for(int z:cover){out.push_back(names[z]);used|=shared.count(names[z]);}
                if(!used)continue;
                sort(out.begin(),out.end());
                ++wins;
                cout<<ps[j]<<" "<<ps[k]<<" "<<h<<" "<<out.size();
                for(int x:out)cout<<" "<<x;
                cout<<"\n";
            }
            for(int x:touched)freq[x]=0;
        }
    }
    cerr<<tests<<" tests, "<<wins<<" wins"<<endl;
}
