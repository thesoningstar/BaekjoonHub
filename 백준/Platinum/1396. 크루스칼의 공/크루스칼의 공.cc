//
//  main.cpp
//  1396_크루스칼의 공
//
//  Created by 손현준 on 2022/08/27.
//

#include <iostream>
#include <vector>
#include<algorithm>
#include <cstring>

#define all(v) v.begin(), v.end()

using namespace std;

int P[101010], l[101010], r[101010];
pair<int,int> ans[101010];
vector<int> g[101010];
int find(int a) {
    return P[a] < 0 ? a : P[a] = find(P[a]);
}
void Union(int a, int b) {
    a = find(a);
    b = find(b);
    if (a != b) {
        if (P[a] > P[b]) swap(a, b);
        P[a] += P[b];
        P[b] = a;
    }
}

int main(int argc, const char * argv[]) {
    ios::sync_with_stdio(false); cin.tie(nullptr); cout.tie(nullptr);
    int n, m; cin >> n >> m;
    vector<tuple<int, int, int>> edge;
    for (int i = 0; i < m; i++) {
        int a, b, c; cin >> a >> b >> c;
        edge.push_back(make_tuple(c, a, b));
    }
    sort(all(edge));
    int q;cin >> q;
    
    vector<pair<int,int>>query(q);
    for (int i = 0; i < q; i++) {
        cin >> query[i].first >> query[i].second;
    }
    
    for (int i = 0; i < q; i++){ l[i] = 1; r[i] = m;}
    while(1){
        for (int i = 1; i <= m; i++) g[i].clear();
        bool check = false;
        for(int i = 0 ; i < q; i++){
            if(l[i]<=r[i]){
                check = true;
                g[(l[i]+r[i])/2].push_back(i);
                
            }
        }
        if(!check)break;
        
        memset(P, -1, sizeof(P));
        int idx = 1;
        for(auto [c,a,b] : edge){
            Union(a,b);
            for(int j : g[idx]){
                if(find(query[j].first) == find(query[j].second)){
                    ans[j].first = c;
                    ans[j].second = abs(P[find(query[j].first)]);
                    r[j] = idx - 1;
                }
                else l[j] = idx +1;
            }
            idx++;
        }
    }
    for (int i = 0 ; i <q ;i++){
        if(l[i]> m ) cout << -1 << "\n";
        else cout << ans[i].first << " "<<ans[i].second << "\n";
    }
}
