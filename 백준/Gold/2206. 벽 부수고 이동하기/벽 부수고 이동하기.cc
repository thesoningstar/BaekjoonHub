#include <iostream>
#include <string>
#include <queue>
using namespace std;

string arr[2000];
int n, m; // y,x
int xy_location[4][2] = {{1,0},{-1,0},{0,-1},{0,1}};
int c[2000][2000][2];
struct st{
  int c_y;
  int c_x;
  int cnt;
  int f;
};


queue<st>q;

int find_short_road(int y,int x,int f,int cnt){
  q.push({y,x,cnt,f});

  while(!q.empty()){
    int t_x = q.front().c_x;
    int t_y = q.front().c_y;
    int t_cnt = q.front().cnt;
    int t_f = q.front().f;

    if(t_x==m-1 && t_y == n-1)return t_cnt+1;
    q.pop();
    for(int i = 0 ; i < 4 ; i++){

      int cur_x = t_x+xy_location[i][0];
      int cur_y = t_y+xy_location[i][1];
      if(cur_x < 0 || cur_x > m-1 || cur_y < 0 || cur_y > n-1 ) continue;
//부순적이 있는 가 ??

      if(arr[cur_y][cur_x]=='0'&&c[cur_y][cur_x][t_f] == 0){
        c[cur_y][cur_x][t_f] =1;
        q.push({cur_y,cur_x,t_cnt+1,t_f});
      }
      else if(arr[cur_y][cur_x]=='1'&&t_f==0){
        c[cur_y][cur_x][f] = 1;
        q.push({cur_y,cur_x,t_cnt+1,1});
      }
    }
  }
  return -1;
}

int main() {
  cin >> n >> m;
  ios_base::sync_with_stdio(0);
  cin.tie(0);
  cout.tie(0);

  for(int i = 0 ; i < n ; i++){
    cin >> arr[i];
  }
  cout << find_short_road(0,0,0,0);
} 