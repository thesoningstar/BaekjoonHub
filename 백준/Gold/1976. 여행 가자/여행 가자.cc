#include<bits/stdc++.h>

using namespace std;
int n , m;
int parent[300];
vector<pair<int,int>>v;
int find(int x){
  if(parent[x]== x) return x;
  return parent[x] = find(parent[x]);
}
void Union(int x, int y){
  x = find(x);
  y = find(y);
  parent[x] = y;
}
void init(){
    ios_base::sync_with_stdio(false);
  cin.tie(0);
  cout.tie(0);
  cin >> n;
  cin >> m;
  for(int i = 1; i  <= n ; i ++)parent[i] = i;
  for(int i = 1 ;i <= n ; i++){
    for(int j = 1 ; j <= n ; j++){
      int temp;
      cin >> temp;
      if(temp) v.push_back(make_pair(i,j));
    }
  }
}
string solve(){
  for(auto i : v){
    Union(i.first,i.second);
  }
  int f = 0;
  while(m--){
    int temp;
    cin >> temp;
    if(f == find(temp)||f==0)f= find(temp);
    else return "NO";
  }
  return "YES";
}
int main(void){

  init();
  cout << solve();


}
