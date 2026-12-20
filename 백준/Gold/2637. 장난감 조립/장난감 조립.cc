#include <bits/stdc++.h>
using namespace std;
int N,M,c[200],dp[200];
vector<vector<pair<int,int>>>v(200);

void input(){
  cin >> N >> M;
  for(int i = 0 ; i < M ; i++ ){
    int temp[3];
    cin >> temp[0] >> temp[1]>>temp[2];
    v[temp[1]].push_back(make_pair(temp[0],temp[2]));
    c[temp[0]] = true; 
  }
}
int Topological_Sort(int k,int value){
  if(dp[k])return dp[k]*value;
  for(auto i : v[k]){
    dp[k]+= Topological_Sort(i.first,i.second);
  }
  if(dp[k] == 0)dp[k] = 1;
  return  dp[k]*value;
}
int main() {
  input();
  for(int i = 1; i <= N ; i++){
    if(c[i]) continue;
    cout << i <<" "<<Topological_Sort(i,1)<<"\n";

  }
} 