#include <iostream>
#include <vector>

using namespace std;

typedef long long ll;
const int MAX = 300001;
vector<int>v[MAX];
ll N , dp[MAX] , ans;
ll dfs(ll n){
  dp[n]  = 1;
  for(auto i: v[n]){
    if(dp[i])continue;
    dp[n] += dfs(i);
  }
  return dp[n];
}

ll ret(ll n){
  return n*(n-1)/2;
}
ll sovle(ll n){
  for(int i = 1  ; i < n+1 ; i++){
    ans += ret(n) - ret(n-dp[i]);
  }
  return ans-ret(n);
}
int main() {
  cin.tie(0);
  cout.tie(0);
  ios::sync_with_stdio(false);
  cin >> N;
  for (int i = 0 ; i < N -1 ; i ++){
    int a , b;
    cin >> a >> b;
    v[a].push_back(b);
    v[b].push_back(a);
  }
  dfs(1);
  cout << sovle(N);
  
}