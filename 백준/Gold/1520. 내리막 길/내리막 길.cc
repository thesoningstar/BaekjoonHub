#include<bits/stdc++.h>
#define MAX 505
using namespace std;
int arr[MAX][MAX];
int dp[MAX][MAX];
int n,m,cnt;
int x[4] = {1,-1,0,0};
int y[4] = {0,0,1,-1};
int find(int a, int b){
  if(a == n && b == m) return 1;

  if(dp[a][b] != -1) return dp[a][b];

  dp[a][b]=0;

  for(int i = 0 ; i < 4 ; i++){
    int tx = a+x[i];
    int ty = b+y[i];
    if(tx <= n &&  ty <= m && ty > 0 && tx > 0 ){
        if(arr[a][b] > arr[tx][ty]){
          dp[a][b] = dp[a][b] + find(tx,ty);
      }
    }
  }
  return dp[a][b];
}
int main() {
  cin >> n >>  m;
  for(int i = 1 ; i <= n ; i++){
    for(int j = 1 ; j <= m ; j++){
      cin >> arr[i][j];
      dp[i][j] = -1;
    }
  }  
  cout << find(1,1);
  
}