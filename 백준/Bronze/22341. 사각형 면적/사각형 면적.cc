#include<bits/stdc++.h>

using namespace std;

int N,C,S_x,S_y,L_x,L_y;
int main(void){
  cin >> N >> C;
  L_x = L_y = N;
  for(int i = 0 ;  i < C ; i++){
    int a,b;
    cin >> a>> b;
    if(L_x < a || L_y < b ) continue;
    if(b * L_x > a * L_y) L_y = b;
    else L_x = a;
  }
  cout << L_x * L_y;
}