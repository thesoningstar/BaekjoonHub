#include<bits/stdc++.h>

using namespace std;
int num ;
int sol(int k)
{
  int cnt = 0;
  while(k)
  {
    if((k%10)%3==0 && k%10 != 0 )cnt++;
    k/=10;
  }
  return cnt;
}
int sol_num;
int main(){
  cin >> num;
  for(int i = 0  ; i < num ; i++){
      sol_num += sol(i+1);
  }
  
  cout << sol_num;



}