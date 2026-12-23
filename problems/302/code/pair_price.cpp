// Look for a cover of the divisible vertices that also meets every
// crossing pair at heights p*(p+1)/2 <= h < p*p.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using Edge=array<int,3>;
mt19937 rng(302);
vector<int> find_cover(int m,int p,int goal,const vector<Edge>& triples,int budget){
    vector<Edge> e;
    for(auto t:triples)if(t[2]<=m)e.push_back(t);
    for(int v=p/2+1;v<=m;++v)e.push_back({p-v,v,0});
    vector<vector<int>> inc(m+1);
    for(int i=0;i<int(e.size());++i)for(int x:e[i])if(x)inc[x].push_back(i);
    vector<int> selected(m+1),count(e.size()),bad,pos(e.size()),age(m+1);
    auto move=[&](int x,int sign){
        selected[x]+=sign;
        for(int i:inc[x]){
            if(sign==1 && !count[i]){
                bad[pos[i]]=bad.back();
                pos[bad.back()]=pos[i];
                bad.pop_back();
            }
            count[i]+=sign;
            if(!count[i]){pos[i]=bad.size();bad.push_back(i);}
        }
    };
    for(int i=0;i<int(e.size());++i){pos[i]=i;bad.push_back(i);}
    int have=0;
    for(int step=1;step<=goal+budget && !bad.empty();++step){
        int i=bad[rng()%bad.size()];
        int x=0,best=-1;
        for(int y:e[i])if(y){
            int score=0;
            for(int j:inc[y])if(!count[j])++score;
            if(score>best || (score==best && age[y]<age[x])){best=score;x=y;}
        }
        if(rng()%5==0)x=e[i][rng()%(e[i][2]?3:2)];
        move(x,1);age[x]=step;
        if(++have>goal){
            int remove=0,loss=100000;
            for(int y=1;y<=m;++y)if(y!=x && selected[y]){
                int score=0;
                for(int j:inc[y])if(count[j]==1)++score;
                if(score<loss || (score==loss && age[y]<age[remove])){loss=score;remove=y;}
            }
            assert(remove);
            move(remove,-1);age[remove]=step;--have;
        }
    }
    vector<int> solution;
    if(bad.empty())for(int x=1;x<=m;++x)if(selected[x])solution.push_back(x);
    return solution;
}
int main(int argc,char**argv){
    if(argc!=4)return 1;
    ifstream samples(argv[1],ios::binary),table(argv[2]);
    int budget=stoi(argv[3]);
    vector<int> g,t{0};
    for(int h=1;h<=63000000;h+=clamp(h/1024,1,1024))g.push_back(h);
    int h,b;
    while(table>>h>>b)t.push_back(h-b);
    vector<int>a(g.size()),v(g.size());
    vector<Edge> triples;
    for(int x=1;x<=719;++x)for(int y=x+1;y<2*x;++y)
        if(x*y%(y-x)==0 && x*y/(y-x)<=719)triples.push_back({x,y,x*y/(y-x)});
    for(int p=2;p<=719;++p){
        bool prime=true;
        for(int k=2;k*k<=p;++k)if(p%k==0)prime=false;
        if(!prime)continue;
        a.swap(v);
        samples.read(reinterpret_cast<char*>(v.data()),4*v.size());
        assert(samples);
        if(p<5)continue;
        vector<int> peak(p);
        for(int i=0;g[i]<p*p;++i)if(2*g[i]>=p*(p+1))
            peak[g[i]/p]=max(peak[g[i]/p],v[i]-a[i]);
        for(int m=p/2+1;m<p;++m)if(peak[m]>max(m-p/2,t[m])){
            auto s=find_cover(m,p,peak[m]-1,triples,budget);
            while(!s.empty() && int(s.size())>max(m-p/2,t[m])){
                auto smaller=find_cover(m,p,int(s.size())-1,triples,budget);
                if(smaller.empty())break;
                s.swap(smaller);
            }
            if(!s.empty()){
                cout<<p<<" "<<m<<" "<<s.size();
                for(int x:s)cout<<" "<<x;
                cout<<"\n";
            }
        }
        cout.flush();
    }
}
