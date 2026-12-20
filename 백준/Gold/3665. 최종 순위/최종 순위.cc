#include<bits/stdc++.h>
#define MAX 505
using namespace std;
int t;
int graph[MAX][MAX];
int Rank[MAX];
int runing[MAX];
int c[MAX];
stack<int>S;
int f = 0;

void bfs(int k,int n){

  if(runing[k]){
    f = 1;
    return;
  }
  if(c[k] == 1)return;
  c[k] = 1;

  for(int i = 1; i <= n ; i++){

    if(graph[k][i] == 1){
      runing[k] = 1;
      bfs(i,n);
      runing[k] = 0;
    }
  }
  S.push(k);
}

void Final_Ranking(){
  int n;
  cin >> n;
  vector<int>v;
  memset(c,0,sizeof(c));
  memset(graph,0,sizeof(graph));
  memset(Rank,0,sizeof(Rank));
  memset(runing,0,sizeof(runing));
  for(int i = 1 ; i <= n ; i++){
    int temp;
    cin >>temp;
    v.push_back(temp);
  }
  for(int i = 0 ; i < n-1; i++){
    for(int j = i+1; j < n ; j++){
      graph[v[i]][v[j]] = 1;
      Rank[v[j]]++;
    }
  }
  int m;
  cin >> m;
  for(int i = 0 ; i < m ; i++){
    int a , b;
    cin >> a >> b;
    if(graph[a][b]){
      graph[a][b] = 0;
      graph[b][a] = 1;
      Rank[b]--;
      Rank[a]++;
    }
    else{
      graph[a][b] = 1;
      graph[b][a] = 0;
      Rank[b]++;
      Rank[a]--;

    }
  } 
  int check = 0;
  for(int i = 1 ; i <= n ; i++){
    if(Rank[i] ==0){
      check++;
      bfs(i,n);
      break;
    }
  }

  if(f == 0&&check&&S.size()==n){
    while(S.size()){
        cout << S.top() <<" ";
        S.pop();
      }
    }
    else{
      cout << "IMPOSSIBLE";
    }
  
  while(S.size())S.pop();
  cout <<"\n";

}
int main(void){
  cin >> t;
  while(t--){
    f= 0;
    Final_Ranking();
  }
}