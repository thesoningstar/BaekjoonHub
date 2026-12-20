#include <bits/stdc++.h>
using namespace std;


long long int left_prefix_sum[100010];
long long int right_prefix_sum[100010];
int cross[100010];
int n;
void init(){
  
  cin >> n;
  for(int i = 0 ; i < n ; i++){
    cin >>cross[i];
  }
  for(int i = 1; i < n ; i++){
    int temp = 0;
    cin >> temp;
    left_prefix_sum[i] = temp+ left_prefix_sum[i-1];
  }
  for(int i = 1; i < n ; i++){
    int temp = 0;
    cin >> temp;
    right_prefix_sum[i] = temp+ right_prefix_sum[i-1];
  }
}
long long int small = 2100000000000;
long long int working=0;
int a,b;
int main(){
  cin.tie(0);
  cout.tie(0);
  init();
  for(int i = 0 ; i < n; i++){
    working = left_prefix_sum[i] + cross[i] + right_prefix_sum[n-1]-right_prefix_sum[i];

    if(small>working){
      small = working;
      a = i;
    }

  }
  cout << a+1 << " " << small;
}
// 4
// 2 3 1 4
// 1 2 3
// 2 5 6

// 5
// 1 2 3 4 5
// 4 3 2 1
// 1 2 3 4