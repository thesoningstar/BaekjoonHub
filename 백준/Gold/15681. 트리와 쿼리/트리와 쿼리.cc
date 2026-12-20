#include <bits/stdc++.h>
using namespace std;
int N, R, Q;
int dp[100001];
bool c[100001];

vector<vector<int>>node;

int dfs(int cur){
  if(c[cur])return dp[cur];
  c[cur] = true;

  for (auto i : node[cur]){
    if(c[i]) continue;
    dp[cur] += dfs(i);
  }
  return dp[cur];

}
void inint(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);

	cin >> N >> R >> Q;
	node.resize(N + 1);
  for(int i = 0 ; i < N -1 ; i++){
    int u , v;
    cin >> u >> v;
    node[u].push_back(v);
    node[v].push_back(u);
    
  }

}
void sol(){
  for (int i = 1; i <= N ; i++){
    dp[i] = 1;
  }
  dfs(R);
  for(int i = 0 ; i < Q ; i++){
    int u;
    cin >> u;
    cout << dp[u]<<"\n";
  }

}
int main() {
  inint();
  sol();

} 