#include <bits/stdc++.h>

using namespace std;

int n,k,b;
vector<int>v;//신호등을 표현 1 , 0
int main() {
  cin >> n >> k >> b;
  for(int i = 0 ; i <= n ; i++){
    v.push_back(1);
  }
  for(int i = 0 ; i <  b ; i++){
    int temp;
    cin >> temp;
    v[temp] = 0;
  }
  int window = 0;

  for(int i = 1; i <= k ; i++){
      window += v[i];
  }
  int big = window;
  for(int i =2; i <= n-k +1; i++ ){
    window += -v[i-1] + v[i+k-1];
    big = max(big,window);
  }
  if(big >= k){
    cout << 0;
  }
  else{
    cout << k - big;
  }


} 