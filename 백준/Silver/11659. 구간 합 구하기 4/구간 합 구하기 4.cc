#include <bits/stdc++.h>>
using namespace std;

int num[1000004];
int prefix[10000004];
int n,m;
// 5 3
// 5 4 3 2 1
// 1 3
// 2 4
// 5 5
int main() {
  cin.tie(0);
  cout.tie(0);
  cin >> n >> m;
  for(int i = 1;  i <= n; i++ ){
    cin >> num[i];
  }
  for(int i = 1; i <= n ; i++){
    prefix[i]  = prefix[i-1] + num[i];
  }
  while(m--){
    int a, b;
    cin >> a >> b;
    cout << prefix[b] - prefix[a-1]<<"\n";

  }
}