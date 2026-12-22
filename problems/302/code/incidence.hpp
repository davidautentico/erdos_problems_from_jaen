// All distinct reciprocal triples through n with prime factors below p.
// For n smallest use (y-n)(z-n)=n^2. Otherwise the smaller
// denominator a gives (n-a)(n+b)=n^2 for the other denominator b.
using Edge=array<int,3>;
constexpr int X=63000000;
vector<int> factor(X+1);
vector<Edge> incident(int n,int p,int limit){
    vector<long long> divs{1};
    for(int k=n;k>1;){
        int q=factor[k],e=0;
        while(k%q==0){++e;k/=q;}
        int len=divs.size();
        long long a=1;
        for(int i=1;i<=2*e && a*q<n;++i){
            a*=q;
            for(int j=0;j<len;++j)if(a*divs[j]<n)divs.push_back(a*divs[j]);
        }
    }
    vector<Edge> edges;
    auto add=[&](int a,int b,long long c){
        if(c<=limit && a<b && b<c && max({factor[a],factor[b],factor[c]})<p)
            edges.push_back({a,b,int(c)});
    };
    for(int d:divs){
        long long v=1LL*n*n/d;
        add(n,n+d,n+v);
        v-=n;
        if(v<n)add(n-d,int(v),n);
        else add(n-d,n,v);
    }
    sort(edges.begin(),edges.end(),[](Edge a,Edge b){return a[2]<b[2];});
    return edges;
}
