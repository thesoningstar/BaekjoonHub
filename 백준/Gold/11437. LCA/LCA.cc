#include <iostream>
#include<vector>
using namespace std;
const int MAX = 50004;
//트리를 구성하고
// 탐색하면서 각 노드의 parent를 저장. 
// LCA 를 찾기 위해서 level를 기억
// 탐색하는 노드의 레벨이 서로 다르다면 같도록 맞춰줌.
vector<int>v[MAX];
int Parent[MAX];
int n,m,L[MAX];
bool c[MAX];

//탐색
void DFS(int parent,int level){
  c[parent] = true;
  L[parent] = level;
  for(auto i : v[parent]){
    if(c[i])continue;
    DFS(i,level+1);
    Parent[i] =parent; 
  }
  c[parent] = false;
}

//LCA
int LCA_find(int a , int b){
  if(L[a]<L[b])swap(a,b);
  int temp = L[a] -L[b];
  //level 일치
  for(int i = 0 ; i < temp ; i++) a = Parent[a];
  // 부모요소를 find
  while(a != b){
    a = Parent[a];
    b = Parent[b];
  }
  return a;
}
void init(){
      cin >> n ;
  for(int i = 0 ; i < n-1 ; i++){
    int a ,b;
    cin >> a >>b;
    v[a].push_back(b);
    v[b].push_back(a);
  }
  DFS(1,1);
  cin >> m;
  for(int i = 0 ; i < m ; i++){
    int a, b;
    cin >> a >> b;
    cout << LCA_find(a,b)<<"\n";
    
}
}
int main() {
  ios_base::sync_with_stdio(0);
  cin.tie(0);
  cout.tie(0);
    init();
  
}