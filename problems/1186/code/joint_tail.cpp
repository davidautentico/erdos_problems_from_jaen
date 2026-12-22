// Optional reconstruction of the last 50 joint-cover rows by greedy covering.
// These floating-point scores only select prices. The verifier is joint.py.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <queue>
#include <unordered_map>
#include <utility>
#include <vector>

using namespace std;
constexpr int primes[] = {2,3,5,7,11,13,17,19,23,29,31,37,41,43};

struct Column {
    int index;
    double gain = 0, cost = 0, price = 0;
    vector<pair<int, int>> entries;
    explicit Column(int v) : index(v) {}
};

double benefit(int j) {
    return min(185-4.*j, 1.2*(178-4.*j))/181;
}

// Approximate the mark cost by the area of single marks in a period of 181.
double area(double x, int u) {
    int k = max(0, int((x/u-4)/181));
    double z = (181*(k+1)+3.)*u;
    double s = 0;
    for (int i = 1; i <= k; ++i) s += .5/((181.*i+3)*(181.*i+4));
    return s/u-k*u/(2*x*x)+pow(max(x-z,0.),2)/(2*z*x*x);
}

void solve(double x, double y) {
    double lo = y ? 1/y : 0, hi = 1/x;
    vector<int> parts{1};
    for (int p : primes)
        for (size_t j = 0; j < parts.size(); ++j) {
            int u = parts[j];
            if (177.*u*p < (y ? y : x)) parts.push_back(p*u);
        }
    sort(parts.begin(), parts.end());
    int n = int(parts.size());
    unordered_map<int, int> index;
    vector<Column> columns;
    vector<double> caps, residual(n,1);
    for (int i = 0; i < n; ++i) {
        int u = parts[i];
        caps.push_back(y ? min(1.,181*(area(y,u)-area(x,u))/(hi-lo)+0.05) : 1.);
        for (int j = 1; j <= 44; ++j) {
            int v = u*j;
            if (!index.count(v)) {
                index[v] = int(columns.size());
                columns.emplace_back(v);
            }
            auto &t = columns[index[v]];
            t.entries.emplace_back(i,j);
            t.gain += benefit(j)*caps[i];
        }
    }
    priority_queue<pair<double, int>> queue;
    for (int k = 0; k < int(columns.size()); ++k) {
        auto &t = columns[k];
        double end = min(hi, 1./(4*t.index));
        t.cost = (end-lo)*(1-2*t.index*(end+lo))/(hi-lo);
        if (t.gain > t.cost) queue.emplace(t.gain/t.cost,k);
    }
    while (!queue.empty()) {
        auto [ratio,k] = queue.top();
        queue.pop();
        auto &t = columns[k];
        if (t.price >= 181./66-1e-8 || ratio < 1.00001) continue;
        double gain = 0, amount = 181./66-t.price;
        for (auto [i,j] : t.entries) {
            if (residual[i] <= 1e-8) continue;
            gain += caps[i]*benefit(j);
            amount = min(amount, residual[i]/benefit(j));
        }
        // Reinsert stale entries with their current score.
        if (gain/t.cost < ratio-1e-8) {
            if (gain/t.cost > 1) queue.emplace(gain/t.cost,k);
            continue;
        }
        t.price += amount;
        for (auto [i,j] : t.entries)
            residual[i] = max(0., residual[i]-amount*benefit(j));
        queue.emplace(gain/t.cost,k);
    }
    printf("%.0f %.0f", x, y);
    for (auto &t : columns)
        if (t.price > 1.e-7)
            printf(" %d %d", t.index, min(1810000000/66, int(ceil(1.e7*t.price))));
    printf("\n");
}

int main() {
    int x = 885000;
    while (x < 500000000) {
        int y = int(x*1.14);
        solve(x,y);
        x = y;
    }
    solve(x,0);
}
