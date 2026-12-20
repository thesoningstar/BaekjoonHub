#include <bits/stdc++.h>
using namespace std;


vector<int> graph[2][100001];
int M,N,X,a,b,up, down,num; 
int dp[100005];

int find_bfs(int num , int k){
  int ret = 1;
  for(auto i : graph[num][k])
  {
    if(!dp[i]){
      ret += find_bfs(num,i);
      dp[i] = 1;
    }
  }
  return ret;
}
int main(void){
  cin >> N >> M >> X ;
  for(int i = 1 ; i <= M ; i++)
  {
    cin >> a >> b;
    graph[0][a].push_back(b);
    graph[1][b].push_back(a);
  }
  down = N - find_bfs(0,X) + 1;
  up = find_bfs(1,X) ;

  cout << up <<" "<<down;
  
}