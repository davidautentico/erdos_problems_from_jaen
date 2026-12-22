// Alternate full replay of the cover prices. Needs roughly 2.8 GB of scratch disk.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Row=array<int,4>; // z,x,y,stage
constexpr int H=63000000;
vector<int> grid;
vector<unsigned> freq(H+1);
vector<unsigned char> covered(H+1);
ifstream stream;
int checks=0;

void verify(int l,int r,const vector<Row>& rows){
    if(l<r){
        int m=(l+r)/2;
        vector<Row> portion;
        for(auto t:rows)if(t[3]<=m)portion.push_back(t);
        verify(l,m,portion);
        portion.clear();
        for(auto t:rows)if(t[3]>m)portion.push_back(t);
        verify(m+1,r,portion);
    }
    int header[2];
    stream.read(reinterpret_cast<char*>(header),sizeof header);
    assert(stream && header[0]==l && header[1]==r);
    vector<int> choice(rows.size());
    for(size_t j=rows.size();j-->0;){
        int pick=rows[j][0];
        for(int i=1;i<3;++i){
            int v=rows[j][i];
            if(freq[v]>freq[pick] || (freq[v]==freq[pick] && v<pick))pick=v;
        }
        choice[j]=pick;
        for(int i=0;i<3;++i)++freq[rows[j][i]];
    }
    int count=0;
    size_t pos=0;
    for(int h:grid){
        while(pos<rows.size() && rows[pos][0]<=h){
            auto t=rows[pos];
            if(!covered[t[0]]&&!covered[t[1]]&&!covered[t[2]]){
                covered[choice[pos]]=1;
                ++count;
            }
            assert(covered[t[0]]||covered[t[1]]||covered[t[2]]);
            ++pos;
        }
        int expected;
        stream.read(reinterpret_cast<char*>(&expected),sizeof expected);
        assert(stream && expected==count);
    }
    for(auto t:rows)for(int i=0;i<3;++i){
        freq[t[i]]=0;covered[t[i]]=0;
    }
    ++checks;
}

int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=2)return 1;
    stream.open(argv[1],ios::binary);
    for(int i=1;i<=H;i+=clamp(i/1024,1,1024))grid.push_back(i);
    vector<int> factor(H+1),stage(5004,-1);
    int index=2;
    for(int p=2;p<=H;++p)if(!factor[p]){
        if(p>=5 && p<=5003)stage[p]=index++;
        for(int v=p;v<=H;v+=p)factor[v]=p;
    }
    assert(index==670);
    vector<int> start;
    vector<FILE*> bins;
    vector<int> counts(22);
    for(int j=2;j<670;j+=(j<66?8:j<162?16:64)){
        start.push_back(j);
        bins.push_back(tmpfile());
        assert(bins.back());
    }
    start.push_back(670);
    vector<long long> divisors;
    int total=0;
    for(int x=2;x<H/2;++x)if(factor[x]<=5003){
        divisors.assign(1,1);
        for(int n=x;n>1;){
            int p=factor[n],e=0;
            while(n%p==0){++e;n/=p;}
            int len=divisors.size();
            long long mul=1;
            for(int j=1;j<=2*e && mul*p<x;++j){
                mul*=p;
                for(int k=0;k<len;++k)if(divisors[k]*mul<x)
                    divisors.push_back(divisors[k]*mul);
            }
        }
        long long xx=1LL*x*x;
        for(long long d:divisors){
            if(d*(H-x)<xx)continue;
            int y=x+d,z=x+xx/d;
            int p=max({factor[x],factor[y],factor[z]});
            if(p<5 || p>5003)continue;
            int j=stage[p],b=upper_bound(start.begin(),start.end(),j)-start.begin()-1;
            Row row{z,x,y,j};
            assert(fwrite(&row,sizeof row,1,bins[b])==1);
            ++counts[b];++total;
        }
    }
    assert(total==174752680);
    cout<<total<<" triples"<<endl;
    factor.clear();factor.shrink_to_fit();
    for(int b=0;b<22;++b){
        rewind(bins[b]);
        vector<Row> rows(counts[b]);
        assert(fread(rows.data(),sizeof(Row),rows.size(),bins[b])==rows.size());
        fclose(bins[b]);
        sort(rows.begin(),rows.end());
        verify(start[b],start[b+1]-1,rows);
        cout<<checks<<" intervals checked"<<endl;
    }
    assert(checks==1314 && stream.peek()==EOF);
}
