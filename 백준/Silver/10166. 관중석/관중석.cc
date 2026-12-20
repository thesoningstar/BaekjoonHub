
#include <bits/stdc++.h>
#define x first
#define y second
#define all(v) v.begin(), v.end()
#define compress(v) sort(all(v)), v.erase(unique(all(v)), v.end())
#define IDX(v, x) lower_bound(all(v), x) - v.begin()
using namespace std;

using uint = unsigned;
using ll = long long;
using ull = unsigned long long;

bitset<2001> chk[2001];

int main(){
    ios_base::sync_with_stdio(false); cin.tie(nullptr);
    int a, b; cin >> a >> b;
    for(int i=a; i<=b; i++){
        for(int j=0; j<i; j++){
            int g = __gcd(i, j);
            chk[i/g][j/g] = true;
        }
    }
    int ans = 0;
    for(int i=0; i<=2000; i++) ans += chk[i].count();
    cout << ans;
}