#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Node {
    ll sum;
    int cnt;
};

int n, q;
vector<ll> d_l, sort_d_l;
vector<Node> seg;
unordered_map<ll, vector<int>> idx_map;

Node init(int node, int start, int end) {
    if (start == end) {
        seg[node] = {sort_d_l[start], 1};
        return seg[node];
    }
    int mid = (start + end) / 2;
    Node L = init(node*2, start, mid);
    Node R = init(node*2+1, mid+1, end);
    seg[node] = {L.sum + R.sum, L.cnt + R.cnt};
    return seg[node];
}

Node update(int node, int start, int end, int target) {
    if (target < start || target > end) return seg[node];
    if (start == end && start == target) {
        seg[node] = {0, 0};
        return seg[node];
    }
    int mid = (start + end) / 2;
    Node L = update(node*2, start, mid, target);
    Node R = update(node*2+1, mid+1, end, target);
    seg[node] = {L.sum + R.sum, L.cnt + R.cnt};
    return seg[node];
}

Node query(int node, int start, int end, int l, int r) {
    if (r < start || end < l) return {0, 0};
    if (l <= start && end <= r) return seg[node];
    int mid = (start + end) / 2;
    Node L = query(node*2, start, mid, l, r);
    Node R = query(node*2+1, mid+1, end, l, r);
    return {L.sum + R.sum, L.cnt + R.cnt};
}

int lower_bound_cnt(int l, int r, ll target) {
    int ans = -1;
    while (l <= r) {
        int mid = (l + r) / 2;
        Node now = query(1, 0, n-1, 0, mid);
        if (now.sum >= target) {
            ans = now.cnt; // 개수
            r = mid - 1;
        } else {
            l = mid + 1;
        }
    }
    return ans;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> n >> q;
    d_l.resize(n);
    sort_d_l.resize(n);
    for (int i = 0; i < n; i++) {
        cin >> d_l[i];
        sort_d_l[i] = d_l[i];
    }
    sort(sort_d_l.begin(), sort_d_l.end(), greater<ll>());

    for (int i = 0; i < n; i++) {
        idx_map[sort_d_l[i]].push_back(i);
    }
    for (auto &kv : idx_map) {
        reverse(kv.second.begin(), kv.second.end());
    }

    vector<array<int,3>> queries;
    for (int i = 0; i < q; i++) {
        int x, p;
        cin >> x >> p;
        queries.push_back({i, x, p});
    }
    sort(queries.begin(), queries.end(),
         [](auto &a, auto &b) {
             if (a[1] != b[1]) return a[1] < b[1];
             if (a[2] != b[2]) return a[2] < b[2];
             return a[0] < b[0];
         });

    seg.assign(4*n, {0, 0});
    init(1, 0, n-1);

    int last_idx = n-1;
    vector<int> res(q);

    for (int i = q-1; i >= 0; i--) {
        auto [idx, x, p] = queries[i];
        x--;
        while (x < last_idx) {
            ll data = d_l[last_idx];
            int sorted_idx = idx_map[data].back();
            idx_map[data].pop_back();
            update(1, 0, n-1, sorted_idx);
            last_idx--;
        }
        int ans = lower_bound_cnt(0, n-1, p);
        res[idx] = ans;
    }

    for (int i = 0; i < q; i++) {
        cout << res[i] << "\n";
    }
}
