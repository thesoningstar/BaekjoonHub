#include<bits/stdc++.h>
using namespace std;

vector<pair<int,pair<int,int>>>v;

int n,m;
int parent[10500];

int find(int x){
  if(x == parent[x]) return x;
  return parent[x] = find(parent[x]);
}
void Union(int x ,int y){
  x = find(x);
  y = find(y);
  if(x != y)parent[x] = y;
}
bool Same_parent(int x,int y){
  x = find(x);
  y = find(y);
  return x == y ? true:false;
}
int w,cnt;
int main() {
  cin >> n >> m ;
  for(int i = 0 ; i < n+1 ; i++)parent[i] = i;
  int a,b,c;
  for(int i = 0 ; i < m ; i ++){

    cin >> a >> b >>c ;
    v.push_back(make_pair(c,make_pair(a,b)));
  }
  sort(v.begin(),v.end());

  for(auto i : v){
    c = i.first;
    a = i.second.first;
    b = i.second.second;
    if(!Same_parent(a,b)){
      w += c;
      cnt++;
      Union(a,b);
    }
    if(cnt == n -1){
      cout <<w;
      break;
    }
  }
} 