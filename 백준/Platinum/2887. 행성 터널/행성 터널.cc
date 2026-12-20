#include<bits/stdc++.h>

using namespace std;


// 11 -15 -15
// 14 -5 -15
// -1 -1 -5
// 10 -4 -1
// 19 -4 19
int n,T;
int parent[100003];
vector<pair<int,int>>vx;
vector<pair<int,int>>vy;
vector<pair<int,int>>vz;
vector<pair<int,pair<int,int>>>v;
void init(){
  cin >> n;
  for(int i = 0 ; i < n+1; i ++)parent[i] = i;
  int cnt = 0;
  T = n;
  while(T--){
    cnt +=1;
    int a, b, c;
    cin >> a >> b >> c;
    vx.push_back(make_pair(a,cnt));
    vy.push_back(make_pair(b,cnt));
    vz.push_back(make_pair(c,cnt));
  }
  sort(vx.begin(),vx.end());
  sort(vy.begin(),vy.end());
  sort(vz.begin(),vz.end());
  for(int i = 0 ; i < vx.size()-1;i++){
    v.push_back(make_pair(abs(vx[i].first-vx[i+1].first),make_pair(vx[i].second,vx[i+1].second)));
    v.push_back(make_pair(abs(vy[i].first - vy[i+1].first),make_pair(vy[i].second,vy[i+1].second)));
    v.push_back(make_pair(abs(vz[i].first - vz[i+1].first),make_pair(vz[i].second,vz[i+1].second)));
  }
  vx.clear();
  vy.clear();
  vz.clear();
  sort(v.begin(),v.end());

}
int find(int x){
  if(parent[x] == x) return x;
  return parent[x] = find(parent[x]);
}
bool check_same_parent(int x , int y){
  x = find(x);
  y = find(y);
  return (x==y )? 0 : 1;
}
int Union(int x, int y){
  x = find(x);
  y = find(y);
  parent[x] = y;
  return 1;
}
int MST(){

  int wight = 0;
  int cnt = 0;
  for(auto i : v){
    if(check_same_parent(i.second.first,i.second.second)){
      wight+= i.first;
      cnt += Union(i.second.first,i.second.second);
    }
    if(cnt ==  n -1)return wight;
  }
  return -1;
}
int main() {
  init();
  cout <<MST();
}