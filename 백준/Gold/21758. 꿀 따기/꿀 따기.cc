#include <iostream>
#include <bits/stdc++.h>
using namespace std;
int n,bee1,bee2,h_bee;
int honey[100099];
int big;
int honey_sum;
void bee_temp(int a, int b)
{
    bee1 =  honey_sum-honey[a]-honey[b];
    bee2 =  bee1;
    big = (max(big,bee1+bee2));
}
void sol()
{
  // 벌통이 가운데 경우 
  for(int i = 1 ; i < n-1 ;i++)
  {
      big = max(honey_sum-honey[0]-honey[n-1]+honey[i],big);
  }
  // 오른쪽 맨끝 경우 
  bee_temp(0,1);
  for(int i = 2 ; i < n-1 ; i++)
  {
    bee1 =  honey_sum-honey[0]-honey[i]; 
    bee2 -= honey[i]; 
    big = (max(big,bee1+bee2));
  }
  //왼쪽 맨 끝 경우 
  bee_temp(n-1,n-2);
  for(int i = n-3 ; i > 0 ; i--)
  {
    bee1 =  honey_sum-honey[n-1]-honey[i]; 
    bee2 -= honey[i]; 
    big = (max(big,bee1+bee2));
  }
  cout << big;
  
}
int main() {
  cin >> n ;
  for(int i = 0 ; i< n ; i++)cin >> honey[i];
  
  for(int i = 0 ; i < n ; i ++)honey_sum += honey[i];

  sol();

}