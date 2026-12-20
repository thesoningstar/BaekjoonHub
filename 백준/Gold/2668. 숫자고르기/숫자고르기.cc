#include <bits/stdc++.h>

using namespace std;

int graph[104];
int n;
int c[104];
vector<int>v;
void In_in(){
    cin >> n ;
    for(int i = 1 ; i <= n ; i++){
        cin >> graph[i];
    }
}
void bfs(int start , int target){
    if(start == target){
        v.push_back(start);
        return;
    }
    if(c[target] == 0){
        c[target] = 1;
         bfs(start,graph[target]);
        c[target] = 0;
    }
}
int main() {
  In_in();
  for(int i = 1; i <= n ; i++){
      bfs(i,graph[i]);
  }
  cout << v.size()<<"\n";
  for(auto i : v){
      cout << i << "\n";
  }
} 