#include <bits/stdc++.h>
#define MAX 1000002
#define MOD 1000000007
using namespace std;

typedef long long ll;




vector<pair<int,ll>>Tree[MAX];

ll dp[MAX];
bool c[MAX];
int n;
ll answer ;
ll find_tree_wight(int v,ll k){
  ll temp = 1;
  c[v] = true;
  for(auto i : Tree[v]){
    if(c[i.first])continue;
    ll res =(find_tree_wight(i.first,v)*i.second)%MOD;
    answer += (res*temp)%MOD;
    answer %=MOD;
    temp =(temp + res) %MOD;
  }
  return temp ;
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(0);
  cin >> n;
  for(int i = 0 ; i < n-1;i++){
    int a,b,c;
    dp[i+1] = 1;
    cin >> a >> b >> c;
    Tree[a].push_back(make_pair(b,c));
    Tree[b].push_back(make_pair(a,c));
  }
  find_tree_wight(1,0);
  cout << answer;
}