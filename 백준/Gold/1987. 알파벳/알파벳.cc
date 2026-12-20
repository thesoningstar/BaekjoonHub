#include<bits/stdc++.h>

using namespace std;

int R, C ;
char board[30][30];
int c[100];
int xy[2][4] = {{1,-1,0,0},{0,0,-1,1}};
void init(){
  cin >> R >> C;
  for(int i = 1 ; i  <= R ; i++){
    string t;
    cin >> t;
    for(int j = 0 ; j < t.size();j++){
      board[i][j+1] = t[j];
    }
  }
  c[0] =1;
  c[board[1][1]]=1;
  return;
}
int long_move_cnt;
void Find_Long_Move(int x,int y,int cnt){
  long_move_cnt = max(long_move_cnt,cnt);
  for(int i = 0 ; i < 4 ; i++){
    int t_x = x + xy[0][i];
    int t_y = y + xy[1][i];

    if(c[board[t_x][t_y]])continue;
    c[board[t_x][t_y]] = 1;
    Find_Long_Move(t_x,t_y,cnt+1);
    c[board[t_x][t_y]] = 0;
  }
}
int main(void){
  init();
  Find_Long_Move(1,1,1);
  
  cout << long_move_cnt;

}