#include <iostream>
using namespace std;


int n , m, cost;
int parent[20000];
int friend_pay[20000];
int find(int x){
  if(parent[x] ==x)return x;
  return parent[x] =find(parent[x]);
}
void Union(int x , int y){
  x = find(x);
  y = find(y);
  if(x==y) return;
  if(friend_pay[x] < friend_pay[y])parent[y] = x;
  else parent[x] = y;
}
int main() {
  for(int i = 0 ; i  < 20000; i++)parent[i] = i;
  
  cin >> n >> m >> cost;
  for(int i = 1 ; i <= n ; i++)cin >> friend_pay[i];
  while(m--){
    int a,b;
    cin >> a >>b;
    Union(a,b);
  }
  int cur_pay = 0;
  for(int i = 1; i <= n; i++){
    if(parent[i] == i)cur_pay+= friend_pay[i];
  }
  if(cost -cur_pay < 0)cout << "Oh no";
  else cout <<cur_pay;
}