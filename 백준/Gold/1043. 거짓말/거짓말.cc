#include <iostream>
#include <vector>
using namespace std;
int parent[100];
int find(int x ){
  if(parent[x] == x) return x;
  return parent[x] = find(parent[x]);
}
vector<vector<int>>party;
void Union(int x , int y){
  x = find(x);
  y = find(y);
  if(x != y){
    if(x < y ) parent[y] = x;
    else parent[x] = y;
  }
  return ;
}
// 전형적인 유니온 파인드 문제!!! 
//파티를 하나의 집합으로 유니온 하자 !!!
//유니온의 결과가 자기 자신이 있는 노드가 있다면 

int n , m;

int main() {
  cin.tie(0);
  cin >> n >> m;
  int temp;
  cin >> temp;
  vector<int>v;
  for(int i = 0 ; i <= n ; i++){
    parent[i] = i;
  }
  for(int i = 0 ; i < temp ; i++){
    int temp2;
    cin >> temp2;
    v.push_back(temp2);
  }
  
  int k = 0;
  for(auto i : v){
    Union(k,i);
    k = i;
  }
  while(m--){
    cin >> temp;
    vector<int>v;
    int temp2;
    for(int i = 0 ; i < temp; i ++){
      cin >> temp2;
      v.push_back(temp2);
    }
    party.push_back(v);
    for(int i = 0 ; i < v.size()-1 ; i++)
      {
        Union(v[i] , v[i+1]);
      }
  }

  
  int cnt = 0;
  for(auto i : party){
    int f = 0;
    for(auto j : i){
      if(find(j) == 0){
        f =1;
        break;
      }
    }
    if(!f)cnt+=1;
  }
  
  cout << cnt;
} 