#include <iostream>
#include <vector>
#include <queue>
#define MAX 101002
using namespace std;

int n, k , m;

vector<int>v[MAX];
bool c[MAX];

void inint(){
  cin >> n >> k >> m;
  for(int i = 0 ; i < m ; i++){
    for(int j = 0 ; j < k ; j++){
      int temp;
      cin >> temp;
      v[i+n+1].push_back(temp);
      v[temp].push_back(i+n+1);   
    }
  }
}
int BFS(){
  queue<pair<int,int>>q;
  q.push(make_pair(1,0));
  c[1] = true;
  while(!q.empty()){
    auto temp = q.front();
    if(temp.first == n)return temp.second+1;
    q.pop();
    for(auto i : v[temp.first]){
      int weight = (i>n);
      if(c[i])continue;
      c[i] = true;
      q.push(make_pair(i,temp.second+weight));
    }
  }
  return -1;
}
int main() {
  cin.tie(0);
  inint();
  cout << BFS();
}