#include <bits/stdc++.h>
#define MAX 2000*2000
using namespace std;

int arr[2000][2000];
int c[2000][2000];
int Rank[MAX];
int parent[MAX];
int R, C;
int change_direction_x[4] = {0,0,1,-1};
int change_direction_y[4] = {1,-1,0,0};
queue<pair<pair<int,int>,int>>Water_Position;
vector<int>Swan_Position;


int find(int x){
  if(parent[x] == x)return x;
  return parent[x] = find(parent[x]);
}

void Union(int x,int y){
  x = find(x);
  y = find(y);
  if(x == y ) return;
  if(Rank[x] > Rank[y]){
    parent[y] = x;
    Rank[x] += Rank[y];
  }
  else{
    parent[x] = y;
    Rank[y] += Rank[x];
  }
}

void diffusion(int y, int x){
  for(int i = 0 ; i < 4; i++){
    int temp_X = x + change_direction_x[i];
    int temp_Y = y + change_direction_y[i];
    if(arr[temp_Y][temp_X] == '.'|| arr[temp_Y][temp_X] == 'L'){
      Union((y-1)*C+x,(temp_Y-1)*C+temp_X);
    }
  }
}
void diffusion_ice(int y, int x,int k){
  for(int i = 0 ; i < 4; i++){
    int temp_X = x + change_direction_x[i];
    int temp_Y = y + change_direction_y[i];
    if(arr[temp_Y][temp_X] == '.'){
      Union((y-1)*C+x,(temp_Y-1)*C+temp_X);
    }
    if(arr[temp_Y][temp_X] == 'X'){ 
      diffusion(temp_Y,temp_X);
      arr[temp_Y][temp_X] = '.';
      Water_Position.push(make_pair(make_pair(temp_Y,temp_X),k+1));
      Union((y-1)*C+x,(temp_Y-1)*C+temp_X);
    }
    if(arr[temp_Y][temp_X] == 'L'){
       Union((y-1)*C+x,(temp_Y-1)*C+temp_X);
    }
  }
}

void set_union(){
  for(int i = 1; i <= R ; i++){
    for(int j = 1 ; j <= C ; j++){
      if(arr[i][j] == '.' || arr[i][j] == 'L' ){
        diffusion(i,j);
      }
    }
  }
}
void print_check(int k){
  cout << k <<endl;
  for(int i = 1 ; i <= R*C ; i++ )
    {
      cout << find(i) <<" ";
      if(i % C == 0)cout<<endl;
    }
  cout << endl ;
}
int Meet_day_Find(){
  int cnt = -1;
  while(!Water_Position.empty()){

    auto temp = Water_Position.front();
  
    // print_check(temp.second);

    Water_Position.pop();

    diffusion_ice(temp.first.first,temp.first.second,temp.second);   
    if(find(Swan_Position[0]) == find(Swan_Position[1])){
      return temp.second+1;
    }
  }
  return -999;
}

int main() {
  for(int i = 0 ; i < MAX;i++){
    parent[i] = i;
    Rank[i] = 1;
  }
  cin >> R >> C;
  for(int i = 1; i <= R ; i++){
      string s;
      cin >> s;
      int j = 1;
      for(auto k : s){
        arr[i][j] = k;
        if(arr[i][j]=='L'){
          Swan_Position.push_back((i-1)*C+j);
          arr[i][j] = '.';
            }
        if(arr[i][j]=='.')Water_Position.push(make_pair(make_pair(i,j),0));
        j +=1;
    }
  }
  set_union();
  
  cout << Meet_day_Find();
  
}