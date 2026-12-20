#include <iostream>

using namespace std;

int num = 1000;                 
bool check[10][10];             
bool setcheck[10][10];       

void click(int row, int col) {
    check[row][col] = !check[row][col];
    if(row-1 >= 0) check[row-1][col] = !check[row-1][col];
    if(row+1 < 10) check[row+1][col] = !check[row+1][col];
    if(col-1 >= 0) check[row][col-1] = !check[row][col-1];
    if(col+1 < 10) check[row][col+1] = !check[row][col+1];
}
int check_lite(){
    int temp = 0;
    for(int r = 1 ; r < 10 ; r++){
        for(int c = 0 ; c < 10 ; c++){
            if(check[r-1][c]){
                click(r, c);
                temp++;
            }
        }
    }
    for(int r = 0 ; r < 10 ; r++)                   // 쭉 검사했는데 켜져있는 전구가 있으면
        for(int c = 0 ; c < 10 ; c++)
            if(check[r][c] == true) return 1000;    // 불가능함, 1000 반환
    return temp;
}

int main(void)
{
    char temp;
    for(int r = 0 ; r < 10 ; r++){
        for(int c = 0 ; c < 10 ; c++){
            cin >> temp;
            if(temp == 'O') setcheck[r][c] = true;        // 처음에 정보 입력 받음
        }
    }
    for(int p = 0 ; p < 1024 ; p++){                                            
        for(int r = 0 ; r < 10 ; r++){
            for(int c = 0 ; c < 10 ; c++){
                check[r][c] = setcheck[r][c];
            }
          }
        int ret = 0;
        for(int i = 0 ; i < 10 ; i++){
            if(p & (1 << i)){   
                ret++;                                  
                click(0, i);
            }
        }
        ret += check_lite();                                    
        if(ret < num) num = ret;                            
    
  }
  cout << (num == 1000 ? -1 : num) << '\n';             
}