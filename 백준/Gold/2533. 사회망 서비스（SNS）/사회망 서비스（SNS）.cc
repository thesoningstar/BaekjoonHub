#include <bits/stdc++.h>

using namespace std;

vector<int>v[1000002];
int dp[1000002][2];
bool c[1000002];
int n;
int cnt,answer;
void DFS(int node){
  c[node] = true;
   dp[node][0]=1;
  for(auto i : v[node]){
    if(c[i])continue;
    DFS(i);
    dp[node][1]+=dp[i][0];
    dp[node][0]+=min(dp[i][1],dp[i][0]);
  }
}
void init(){
  cin >> n;
  for(int i = 0 ; i < n-1; i++){
    int a,b;
    cin >>a >> b;
    v[a].push_back(b);
    v[b].push_back(a);
  }
}
int main() {
  init();
  DFS(1);

  cout << min(dp[1][0],dp[1][1]);
}