#include <bits/stdc++.h>
using namespace std;

// 첫째 줄에 지도의 세로 크기 N과 가로 크기 M이 주어진다. (3 ≤ N, M ≤ 8)
// 둘째 줄부터 N개의 줄에 지도의 모양이 주어진다. 0은 빈 칸, 1은 벽, 2는 바이러스가 있는 위치이다. 2의 개수는 2보다 크거나 같고, 10보다 작거나 같은 자연수이다.
// 빈 칸의 개수는 3개 이상이다
// 1 은 빈칸 
int n,m;
vector<pair<int,int>>wall_location;
vector<pair<int,int>>virus_location;
int arr[10][10];
bool c[10][10];
int x_c[4] = {0,0,1,-1};
int y_c[4] = {1,-1,0,0};
int cnt,safe_cnt;
void dfs(int y,int x){

  // if(c[y][x]) return;
  // c[y][x] = 1;
  for(int i = 0 ; i < 4; i++){
    int t_y = y + y_c[i];
    int t_x = x + x_c[i];
    if(arr[t_y][t_x]== -1 && !c[t_y][t_x]){
      c[t_y][t_x] = 1;
      dfs(t_y,t_x);
      cnt++;
    }
  }
    
}
// -1빈 공간 
// 0이 벽 
void init(){
    cin >> n >> m;
  for(int i = 1 ; i <= n ;i++){
    for(int j = 1; j <= m ; j++){
      int temp;
      cin >> temp;
      if(temp == 0) {
        temp = -1;
        safe_cnt++;
        wall_location.push_back(make_pair(i,j));
      }
      if(temp == 1)temp = 0;
      if(temp == 2)virus_location.push_back(make_pair(i,j));
      arr[i][j] = temp;
    }
  }

}
int small = 0;
int find_safe(){
  for(int i = 0 ; i < wall_location.size()-2;i++){
    for(int j = i+1 ;  j < wall_location.size()-1;j++){
      for(int k = j+1; k < wall_location.size();k++ ){
          cnt =0;
          memset(c,0,sizeof(c));
          c[wall_location[i].first][wall_location[i].second] = 1;
          c[wall_location[j].first][wall_location[j].second] = 1;
          c[wall_location[k].first][wall_location[k].second] = 1;    
          for(auto l : virus_location){
            dfs(l.first,l.second);         
          }
          small = max(small,safe_cnt-cnt-3);
      }
    }

  }
  
  return small;
}
int main() {
  init();
  cout << find_safe();

} 