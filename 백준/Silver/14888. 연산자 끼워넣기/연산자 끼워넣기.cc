#include <bits/stdc++.h>
 // 덧셈(+)의 개수, 뺄셈(-)의 개수, 곱셈(×)의 개수, 나눗셈(÷)의 개수
using namespace std;
vector<int>Arithmetic_operation_cnt;
int num[20],n;
int big =  -2100000000;
int small = 2100000000;
int c[20];
int Arithmetic_operation(int a,int b, int n){
  if(n == 0)return a+b;
  else if(n==1) return a-b;
  else if(n==2) return a*b;
  else return a/b;
}

void Calculation_result(int curent_num,int cnt){

  if(cnt == n){
    big = max(big,curent_num);
    small = min(small,curent_num);
    return;
  }
  for(int i = 0 ; i < n-1 ;i++){
    if(c[i])continue;
    c[i] = 1;
  Calculation_result(Arithmetic_operation(curent_num,num[cnt],Arithmetic_operation_cnt[i]),cnt+1);
    c[i] = 0;
  }
}
void init(){
    cin >> n;
  for(int i = 0 ; i< n ; i++)cin >> num[i];
  for(int i = 0; i < 4; i++){
    int temp;
    cin >> temp;
    for(int j = 0 ; j < temp ; j++){
      Arithmetic_operation_cnt.push_back(i);
    }
  }
}
int main() {

  init();
  Calculation_result(num[0],1);
  cout << big << "\n"<<small;
}