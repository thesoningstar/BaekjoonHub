#include<bits/stdc++.h>
#define MAX 20

using namespace std;

int board[MAX];
int n;
int queen_cnt;
bool promising(int cnt){
  for(int i = 0; i < cnt ; i++){
    if(board[cnt] == board[i] || cnt - i == abs(board[cnt]-board[i])){
      return false;
    }
  }
  return 1;
}
void N_queen(int cnt){
  if( cnt == n ){
    queen_cnt++;
    return;
  }
for(int i = 0 ; i < n ; i++){
  board[cnt] = i;
  if(promising(cnt)){
    N_queen(cnt+1);
  }
}

}
int main() {
  cin  >> n;
  N_queen(0);
  cout << queen_cnt;
}