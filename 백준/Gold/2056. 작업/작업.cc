#include <bits/stdc++.h>
#define MAX 100004
using namespace std;
int work_time[MAX],c[MAX],n,dp[MAX];
vector<vector<int>>v(MAX);
vector<int>T;
stack<int>S;

void bfs(int t){

  for(auto i : v[t]){
    if(c[i]) continue;
    c[i] = true;
    bfs(i);
  }
  S.push(t);

}
void input(){
  cin >> n;
  for(int i = 1 ; i <= n ; i++){
    int temp= 0;
    cin >> work_time[i] >> temp;
    if(!temp)dp[i] = work_time[i];
    for(int j = 0 ;  j < temp ; j++){
      int k = 0;
      cin >> k;
      v[k].push_back(i);
    }
  }
}
void Topological_sort(){
  for(int i = 1 ; i <= n ; i++){
    if(c[i]) continue;
    c[i] = true;
    bfs(i);
  }
  while(S.size()){
    T.push_back(S.top());
    S.pop();
  }
}
int dp_work_time(){
  int sol = 0;
  for(auto i : T){
    for(auto j : v[i] ){
      dp[j] = max(work_time[j]+dp[i],dp[j]);
    }
  }
  for(int i = 1 ; i <= n ; i++){
    sol = max(sol,dp[i]);
  }
  return sol;
}
int main() {
  input();
  Topological_sort();
  cout << dp_work_time();
} 