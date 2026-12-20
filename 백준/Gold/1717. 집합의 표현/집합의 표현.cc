#include <bits/stdc++.h>
#define MAX 10000003
using namespace std;
int n, m;
int parent[MAX];

int find(int x){
  if(x == parent[x]) return x;
  return parent[x] = find(parent[x]);
}
bool same_parent(int x, int y){
  x = find(x);
  y = find(y);
  return x == y ? 1 : 0;
}
void Union(int x,int y){
  x = find(x);
  y = find(y);
  if(x == y) return;
  else{
    parent[x]=y;
  }
}

int main(void){
  cin >> n >> m;
  ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
  for(int i = 0; i <= n ; i++)parent[i] = i;

  while(m--){
    int t,a,b;
    cin >> t >> a >> b;

    if(!t){
      Union(a,b);
    }
    else{
      if(same_parent(a,b))cout<<"YES\n";
      else cout << "NO\n";
    }

  }


} 