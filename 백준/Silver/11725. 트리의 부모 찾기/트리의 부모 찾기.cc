#include <iostream>
#include <vector>
using namespace std;
int n;
vector<int>v[1000003];
bool c[1000003];
int parent_node[1000003];
void Tree_travel(int parent,int k){
  if(c[k])return;
  c[k] = true;
  parent_node[k] = parent;
  for(auto i:v[k]){
    if(c[i])continue;
    Tree_travel(k,i);
  }
}
int main() {
  cin >> n ;
  for(int i = 0 ; i < n-1 ; i++){
    int a,b;
    cin >> a >>b;
    v[a].push_back(b);
    v[b].push_back(a);
  }
  Tree_travel(1,1);
  for(int i = 2; i <= n ; i++){
    cout << parent_node[i]<<"\n";
  }
}