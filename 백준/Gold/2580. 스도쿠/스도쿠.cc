#include<bits/stdc++.h>
#define endl "\n"
#define MAX 9

using namespace std;

int sudoku[MAX][MAX];
bool row[MAX][MAX];
bool column[MAX][MAX];
bool squar[MAX][MAX];


void check_flag(int i, int j){
  row[i][sudoku[i][j]] = true;
   column[j][sudoku[i][j]] = true;
   squar[(i/3)*3+(j/3)][sudoku[i][j]] = true;
}
void print_line(){
  for(int i = 0 ; i < MAX ; i ++){
    for(int j = 0 ; j < MAX ; j++){
      cout << sudoku[i][j]<<" ";
    }
    cout <<endl;
  }
}
bool check_false(int x, int y, int i){
  return !(row[x][i]||column[y][i]||squar[(x/3)*3+(y/3)][i]);
}

void find_sudoku_solve(int cnt){
    int x = cnt/MAX;
    int y = cnt%MAX;
    if(cnt == 81){
      print_line();
      exit(0);
    }
   
    if(sudoku[x][y]==0){
      for(int i = 1 ; i <= MAX ; i++){
        if(check_false(x,y,i)){
          row[x][i] = true;
          column[y][i] = true;
          squar[(x/3)*3 + (y/3)][i] = true;
          sudoku[x][y] = i;
          find_sudoku_solve(cnt+1);
          row[x][i] = false;
          column[y][i] = false;
          squar[(x/3)*3 + (y/3)][i] = false;
          sudoku[x][y] = 0;
          
        }
      }
    }
    else find_sudoku_solve(cnt+1);
}
int main() {
  for(int i= 0 ; i < MAX ; i++){
    for(int j = 0 ; j < MAX ; j++){
      int temp = 0;
      cin >> temp;
      sudoku[i][j] = temp;
      if(temp)check_flag(i,j);
    }
  }
  find_sudoku_solve(0);
}
  