#include <iostream>

using namespace std;

const int MAX = 1002;
int n,dp[MAX],arr[MAX],ans = 0;

int main() {
  cin >> n;
  for(int i = 1 ; i <=n ; i++){
    int temp;
    cin >> temp;
    arr[i] = temp;
  }
  for(int i = 1; i <= n-1; i++){
    for(int j = i+1 ; j <= n ; j++){
      if(arr[i]<arr[j]){
        dp[j] = max(dp[j],dp[i] +1);
        ans = max(ans,dp[j]);
      }
    }
  }
  cout << ans+1;
}