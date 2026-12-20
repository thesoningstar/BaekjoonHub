#include<bits/stdc++.h>
#define F_I ios_base::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;

vector<vector<pair<int,int>>>bridge(100001);
bool c[100001];
int n,m;
int start,last;
void input(){
    cin >> n >> m;
  for(int i = 0 ; i < m ; i++){
    int a,b,c;
    cin >> a >> b >> c;
    bridge[a].push_back(make_pair(b,c));
    bridge[b].push_back(make_pair(a,c));
  }
  cin >> start >> last;
}
int f;
void DFS(int t,int k){
  if(last == t)f = 1 ;
  c[t] = true;
  for(auto i : bridge[t]){
    if(c[i.first])continue;
    if(i.second >= k)DFS(i.first,k);
  }
}
int lower_bound(){
  int high = 1000000005;
  int low = 1;
  int ans;
  while(low <= high){
    int mid = (low+high)/2;
    f = 0;
    memset(c,0,sizeof(c));
    DFS(start,mid);
    if(f == 1){
      ans = mid;
      low  = mid+1;
    }
    else{
      high = mid -1;
    }
  }
  return ans;
}
int main(void){
  F_I;
  input();
  cout <<lower_bound();

}