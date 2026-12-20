#include <iostream>
using namespace std;
int dp[20][20];
int N,M,K;
int k_x,k_y;

int main(void){
  cin >> N >> M >> K;
  int cnt = 0;
  for(int i = 1;i <= N; i++){
    for(int j = 1; j <= M ; j++){
      cnt++;
      if(cnt == K){
         k_x = j;
         k_y = i;
      }
    }
  }
  dp[1][1] = 1;
  for(int i = 1; i <= N; i++){
    for(int j = 1; j <= M ; j++){
      if(i == 1 && j ==1) continue;
      else if((i < k_y) && (j > k_x))dp[i][j] = 0;
      else if((i > k_y) && (j < k_x))dp[i][j] = 0;
      else dp[i][j] = dp[i-1][j] + dp[i][j-1];   
    }
  }
  cout <<dp[N][M];
}