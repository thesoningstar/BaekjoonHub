#include <bits/stdc++.h>
#define x first
#define y second
using namespace std;

typedef pair<int, int> p;

int sumX[1010101];
int sumY[1010101];
vector<p> v;

int main(){
	ios_base::sync_with_stdio(0); cin.tie(0);
	int n; cin >> n; v.resize(n);
	for(int i=0; i<n; i++){
		cin >> v[i].x >> v[i].y;
		v[i].x += 500005;
		v[i].y += 500005;
	}

	for(int i=0; i<n; i++){
		p now = v[i], nxt = v[(i+1)%n];
		if(now.y == nxt.y){
			sumX[min(now.x, nxt.x)]++;
			sumX[max(now.x, nxt.x)]--;
		}else{
			sumY[min(now.y, nxt.y)]++;
			sumY[max(now.y, nxt.y)]--;
		}
	}

	for(int i=1; i<1010101; i++){
		sumX[i] += sumX[i-1];
		sumY[i] += sumY[i-1];
	}

	int ans = max(*max_element(sumX, sumX+1010101), *max_element(sumY, sumY+1010101));
	cout << ans << "\n";
}