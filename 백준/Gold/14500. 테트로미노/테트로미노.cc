#include <iostream>
#define MAX 503
using namespace std;
int arr[MAX][MAX];
bool c[MAX][MAX];
int n,m;
int max_num;
int xy[2][4] = {{1,-1,0,0},{0,0,-1,1}};
//테트로미노
//접근1 각 좌표에서 깊이 우선으로 모든 경로를 탐색하자 
bool check_True(int _x , int _y,int _i){
  return (_x+xy[0][_i] == m+1 || _x + xy[0][_i] == 0 || _y+xy[1][_i] == 0 || _y+xy[1][_i] == n+1)? 0 :1 ;
}
void Find_rectangle(int x,int y,int num,int index){
  if(index == 3){
    max_num = max(num,max_num);return;
  }
  for(int i = 0 ; i < 4; i++){
    if(check_True(x,y,i)&&c[y+xy[1][i]][x+xy[0][i]] == false){
      c[y][x] = true;
      Find_rectangle(x+xy[0][i],y+xy[1][i],num+arr[y+xy[1][i]][x+xy[0][i]],index +1);
      c[y][x] = false;
    }
  }
}
void inint(){
    cin >>  n >> m;
  for(int i =1; i <= n ; i++){
    for(int j = 1 ; j <= m ; j++){
      cin >> arr[i][j];
    }
  }
}
int No_making_rectangle(int x ,int y){
  int temp;
  //ㅏ ㅗ ㅜ ㅓ 의 경우에 dfs로 making이 불가능 하여 따로 생성한다.
  //배열을 1,1 부터 생성했기 때문에 그냥 모든 방향의 값을 판단하자 !! 
  temp = arr[y][x] + arr[y][x+1] + arr[y][x+2]+max(arr[y+1][x+1],arr[y-1][x+1]);
  temp = max(temp,arr[y+1][x] + arr[y+2][x] + arr[y][x] +max(arr[y+1][x+1],arr[y+1][x-1]));
  return temp;
}
void sol(){
  for(int i = 1 ; i <= n ; i++){
    for(int j = 1; j <= m ; j++){
      Find_rectangle(j,i,arr[i][j],0);
      max_num= max(max_num,No_making_rectangle(j,i));
    }
  }

}
int main() {
  inint();
  sol();
  cout << max_num ;
}