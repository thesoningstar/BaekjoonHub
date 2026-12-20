#include<bits/stdc++.h>

using namespace std;
int graph[105][105];
int N;
int k;
struct st2{
  int x;
  int y;
};
vector<st2>snake = {{1,1}};
struct st{
  int n;
  char r;
};
int head = 1;
// 방향 0 : 위 , 1 : 오른쪽 :, 2 : 아래 3. 윈쪽
struct xy{
  int x_;
  int y_;
}XY[4] = {{0,-1},{1,0},{0,1},{-1,0}};

queue<st>q;
int direction(char _k){
  
  if(_k == 'D')return (head +1 )%4;
  else
    if(head-1 < 0) return 3; 
    return (head - 1 ) % 4;
}

int check_game_over(){
  int check_X = snake.front().x;
  int check_y = snake.front().y;
  
  if (check_X == 0 || check_X == N+1 || check_y == 0 || check_y == N+1) 
  {
    return 0;
  }
  int num = 0;
  for(auto i : snake){
    if(check_X == i.x && check_y == i.y && num != 0){
       return 0;
    }
    num++;
  }
  return 1;
}
int check_eat(){
  if(graph[snake.front().x][snake.front().y] == 1){
    graph[snake.front().x][snake.front().y] = 0;
    return 1;
    
  }
  else return 0;
}
int sol(){
  int temp = q.front().n;
  for(int i = 1 ; i < 10004 ; i++){
    snake.insert(snake.begin(),{snake.front().x + XY[head].x_,snake.front().y + XY[head].y_});
    //cout << snake.front().x <<"  " << snake.front().y<<"\n";
    if(!check_game_over())return(i);

    if(!check_eat()) snake.pop_back();
    
    //for(auto i : snake) cout << "-" ;
    if(i == temp){
      head = direction(q.front().r);
      q.pop();
      temp = q.front().n;
    }
  }
  return 999;
}
int main() {
  cin >> N;
  cin >> k;
  for(int i = 0; i <  k ; i++){
    int a ,b;
    cin >> b >> a;
    graph[a][b] = 1;
  }
  cin >> k;
  for(int i = 0 ; i  < k ; i++){
    int a;
    char c;
    cin >>a >> c;
    q.push({a,c});
  }
  cout << sol();
}