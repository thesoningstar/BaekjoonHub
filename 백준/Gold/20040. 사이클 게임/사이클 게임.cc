#include <bits/stdc++.h>
using namespace std;
int parent[500001];
int Rank[500001];
int n,m,cnt,f;
int find(int x){
  if(parent[x] == x)return x;
  return parent[x] = find(parent[x]);
}
bool Union(int x, int y){
  x = find(x);
  y = find(y);
  if(x==y)return true;
  else{
    if(Rank[x] > Rank[y]){
      parent[y] = x;
      Rank[x] += Rank[y];
    }else{
      parent[x] = y;
      Rank[y] += Rank[x];
    }
    return false;
  }
}


int main() {
  cin.tie(0);ios::sync_with_stdio(false);
  cin >> n >> m ;
  for(int i = 0 ; i <= n ; i++){
    parent[i] = i;
    Rank[i] = 1;
    }
  while(m--){
    cnt++;
    int a,b;
    cin >>a >> b;
    if(Union(a,b)&&!f){
      f = cnt;
    }
  }
  cout << f;
}