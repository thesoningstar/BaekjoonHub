#include <bits/stdc++.h>
#define ll long long
using namespace std;

struct Node {
    bool parity;        // 루트와의 패리티
    ll a, b;            // 두 가지 경우의 값
};

vector<Node> v;
ll min_total = 0;
int parent[200005];
int cur_money[200005][2];
ll N, D;

// find 함수: 루트와 parity 반환
pair<bool,int> find(int x) {
    if (parent[x] == x) return {v[x].parity, x};
    auto t = find(parent[x]);
    v[x].parity ^= t.first; // 경로 압축하면서 parity 갱신
    parent[x] = t.second;
    return {v[x].parity, parent[x]};
}

// root 노드 최소 비용
ll money_(int x) {
    return min(v[x].a, v[x].b);
}

// Union 함수
void Union(int x, int y, bool type) {
    // type == false (0) : 같은 집합, parity 같게
    // type == true (1)  : 다른 집합, parity 다르게

    auto X = find(x);
    auto Y = find(y);

    if (X.second == Y.second) return; // 이미 같은 집합

    int rx = X.second;
    int ry = Y.second;

    ll before = money_(rx) + money_(ry);

    // parity 차이를 계산
    bool diff = X.first ^ Y.first ^ type;

    // ry를 rx 밑으로 붙임
    parent[ry] = rx;
    if (diff) {
        // ry의 parity 반전
        swap(v[ry].a, v[ry].b);
        v[ry].parity ^= 1;
    }

    // 값 합치기
    v[rx].a += v[ry].a;
    v[rx].b += v[ry].b;

    ll after = money_(rx);
    min_total += after - before;
}

// 값 업데이트 (t == 2 or 3)
void update(int x, int idx, ll y) {
    auto X = find(x);
    int root = X.second;
    ll before = money_(root);

    ll delta = y - cur_money[x][idx];
    cur_money[x][idx] = y;

    if ((X.first == 0 && idx == 0) || (X.first == 1 && idx == 1)) {
        v[root].a += delta;
    } else {
        v[root].b += delta;
    }

    ll after = money_(root);
    min_total += after - before;
}

void designer_query(ll t, ll x, ll y) {
    if (t == 0 || t == 1) {
        Union(x, y, t == 1);
    } else if (t == 2) {
        update(x, 0, y);
    } else if (t == 3) {
        update(x, 1, y);
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    cin >> N >> D;
    v.resize(N + 1);

    for (int i = 1; i <= N; i++) {
        parent[i] = i;
        ll a, b;
        cin >> a >> b;
        cur_money[i][0] = a;
        cur_money[i][1] = b;
        v[i] = {0, a, b};
        min_total += min(a, b);
    }

    for (int i = 0; i < D; i++) {
        ll t, a, b;
        cin >> t >> a >> b;
        designer_query(t, a, b);
    }

    cout << min_total << "\n";

    int T;
    cin >> T;
    for (int i = 0; i < T; i++) {
        ll t, a, b;
        cin >> t >> a >> b;
        designer_query(t, a, b);
        cout << min_total << "\n";
    }

    return 0;
}
