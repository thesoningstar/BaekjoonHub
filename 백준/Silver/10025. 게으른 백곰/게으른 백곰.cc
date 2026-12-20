#include <iostream>
#include<bits/stdc++.h>
using namespace std;
int n , k;
int x[2000004];
int window;
int big;
int main() {
  cin >> n >> k;
  for(int i = 0 ; i < n ; i++){
    int a,g;
    cin >> g>>a;
    x[a] = g;
  }
  big = window;
  if(k >= 500000){
    for(int i = 0; i <= 1000000;i++){
      window+=x[i];
    }
     cout<<window;
  
  }
   
  else{
    for(int i = 0; i <= k*2;i++){
      window+=x[i];
    }
    for(int i = 1; i <= 2000004-(k*2+1);i++){
      window += -x[i-1] + x[i+k*2];
      big = max(big,window);


    }
    cout << big;
  }
} 
