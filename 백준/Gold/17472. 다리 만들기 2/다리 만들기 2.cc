#include<bits/stdc++.h>

using namespace std;

//모든 다리가 연결만 되어 있다면 가능 ??

vector<pair<int,pair<int,int>>>v;

int N,M;
int cnt = 2;
int island[105][105];
int x[4] = {1,-1,0,0};
int y[4] = {0,0,1,-1};
int c[10];
int parent[10];
void bfs(int Y, int X,int cnt){
  for(int i = 0 ; i < 4;  i++){
    if(island[Y+y[i]][X+x[i]]==1){
        island[Y+y[i]][X+x[i]]=cnt;
        bfs(Y+y[i],X+x[i],cnt);
    }
  }
}

void Make_bridge(){
  for(int i = 1; i <= N; i++ ){
    int start = 0;
    int v1 = 0;
    for(int j = 1;  j <= M ; j++ ){
      if(island[i][j] == 0 )continue;
      if(v1 == 0 || island[i][j] == v1){
        start = j;
        v1 = island[i][j];
      }
      else{
        if(j-start-1 >=2  ){
          v.push_back(make_pair(j-start-1,make_pair(v1,island[i][j])));
        }
        start = j;
        v1 = island[i][j];
      }
    }
  }
  
   for(int i = 1; i <= M; i++ ){
    int start = 0;
    int v1 = 0;
    for(int j = 1;  j <= N ; j++ ){
      if(island[j][i] == 0 )continue;
      if(v1 == 0 || island[j][i] == v1){
        start = j;
        v1 = island[j][i];
      }
      else{
        if(j-start-1 >=2  ){
          v.push_back(make_pair(j-start-1,make_pair(v1,island[j][i])));        
        }
        start = j;
        v1 = island[j][i];
      }
    }
  }
}


void Find_Island(int y , int x){
  for(int i = 1 ; i <= N ; i++){
    for(int j = 1; j <= M ;j++){
      if(island[i][j] == 1){
        island[i][j] = cnt;
        bfs(i,j,cnt);
        cnt++;
      }
    }
  }
  cnt--;
}

int Find_Parent(int x){
  if(parent[x] ==x) return x;
  else return parent[x] = Find_Parent(parent[x]);
}

bool Same_Parent(int x, int y){
  x = Find_Parent(x);
  y = Find_Parent(y);
  if(x == y) return true;
  else return false;
}
void Union(int x, int y){
  x = Find_Parent(x);
  y = Find_Parent(y);
  if(x != y) parent[y] = x;
}
int MST(){

  int Mst_num = 0;
  for(int i = 0 ; i <= 10; i++) parent[i] = i;
  for(int i = 0 ; i < v.size();i++){
   
    if(Same_Parent(v[i].second.first,v[i].second.second)== false)
    {
      Union(v[i].second.first,v[i].second.second);
      Mst_num += v[i].first;
      cnt--;
      
    }
  }
  if(cnt == 2) return Mst_num;
  return -1;
}
int main(void){
  cin >> N >> M;
  for(int i = 1; i <= N ;i++){
    for(int j = 1 ; j <=M ; j++)
      {
          cin >> island[i][j];
      }
  }
  
  Find_Island(1,1);
  Make_bridge();

  sort(v.begin(),v.end());
  cout << MST();
}