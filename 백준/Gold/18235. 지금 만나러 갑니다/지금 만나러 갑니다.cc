#include<iostream>
#include<queue>

using namespace std;

int N, A, B;
int ans = 987654321;
int idx = 0;
bool a[500001][20];
//bool b[500001][20];

void dfs(int s, int cnt) {
	int dist = (1 << cnt);
	//cout << s << ' ' << cnt << '\n';
	if (cnt >= idx) return;
	if (s + dist <= N) {
		if (a[s + dist][cnt] == false) {
			a[s + dist][cnt] = true;
			dfs(s + dist, cnt + 1);
		}
	}
	if (s - dist > 0) {
		if (a[s - dist][cnt] == false) {
			a[s - dist][cnt] = true;
			dfs(s - dist, cnt + 1);
		}
	}
}

void dfs2(int s, int cnt) {
	int dist = (1 << cnt);
	//cout << s << ' ' << cnt << '\n';
	if (cnt >= idx) return;
	if (s + dist <= N) {
		//cout << s + dist << ' '<<a[s+dist][cnt]<<'\n';
		if (a[s + dist][cnt] == true) {
			if (ans > cnt) {
				ans = cnt;
			}
		}
		else {
			a[s + dist][cnt] = true;
			dfs2(s + dist, cnt + 1);
		}
	}
	if (s - dist > 0) {
		//cout << s - dist << ' '<<a[s-dist][cnt]<<'\n';
		if (a[s - dist][cnt]) {
			if (ans > cnt) {
				ans = cnt;
				//return;
			}
		}
		else {
			a[s - dist][cnt] = true;
			dfs2(s - dist, cnt + 1);
		}
	}

}

int main() {
	ios_base::sync_with_stdio(0);
	cin.tie(0);

	cin >> N >> A >> B;
	while (true) {
		if (N <= (1 << idx))
			break;
		idx++;
	}
	dfs(A, 0);
	
	dfs2(B, 0);
	if (ans == 987654321) {
		cout << -1 << '\n';
	}
	else {
		cout << ans+1 << '\n';
	}
	return 0;
}