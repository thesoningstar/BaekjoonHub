#include<bits/stdc++.h>

using namespace std;



int parent[1004];
int n,m,cnt,money;
vector<pair<int,pair<int,int>>>v;
bool compare(pair<int,pair<int,int>> x, pair<int,pair<int,int>> y){
  return x < y ? 1 : 0;
}

int find(int x){
  if(parent[x] == x )return x;
  return parent[x] = find(parent[x]);
}
bool same_parent(int x, int y){
  x = find(x);
  y = find(y);
  return x == y ? 1 : 0;
}
void Union(int x , int y){
  x = find(x);
  y = find(y);
  parent[x]  = y;
}
void init(){
  ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
  cin >> n;
  cin >> m;
  for(int i = 1; i <= n ; i++) parent[i] = i;
  while(m--){
    int a, b,c;
    cin >> a >> b >>c;
    v.push_back(make_pair(c,make_pair(a,b)));
  }

  sort(v.begin(),v.end(),compare);
}
int main() {
  init();
  while(cnt != n-1){
    for(auto i : v){
      int a = i.second.first;
      int b = i.second.second;
      int c = i.first; 
      if(!same_parent(a,b)){
        Union(a,b);
        cnt++;
        money+=c;
      }
    }
  }
  cout << money;
} 