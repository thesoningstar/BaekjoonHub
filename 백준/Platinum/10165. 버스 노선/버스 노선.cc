#include <bits/stdc++.h>
using namespace std;
typedef pair<int, int> pi;
const int MAX = 500011;
int N, M;
vector<pair<pi, int>> v;
bool check[MAX];

bool cmp(pair<pi, int> p1, pair<pi, int> p2) {
	if (p1.first.first == p2.first.first)
		return p1.first.second > p2.first.second;
	return p1.first.first < p2.first.first;
}
int main() {
	cin.tie(0)->sync_with_stdio(0);

	cin >> N >> M;
	for (int i = 0; i < M; i++) {
		int a, b;
		cin >> a >> b;
		if (a < b) {
			v.push_back({ {a,b}, i });
			v.push_back({{ a + N, b + N }, i});
		}
		else
			v.push_back({ { a, b + N }, i });
	}
	sort(v.begin(),v.end(), cmp);
  int left = 0, right = 0;
	for (int i = 0; i < v.size(); i++) {
		int temp1 = v[i].first.first;
	  int temp2 = v[i].first.second;
		int index = v[i].second;
		if (check[index])
			continue;
		if (left <= temp1 && temp2 <= right) {
			check[index] = true;
			continue;
		}
		left = temp1;
		right = temp2;
	}
	for (int i = 0; i < M; i++) {
		if (!check[i]) cout << i + 1 << " ";
    
	}
}