#include <iostream>
#include <algorithm>
using namespace std;

int coin[100];
long long int t;
int n;
int cnt;
void sol(long long int _t)
{
  cnt = 0;
  while(_t)
  {
    cnt = cnt + coin[_t%100];
    _t = _t/100;
  }

  cout <<cnt<<endl;
  
}
int main()
{
  for(int i = 0 ; i < 100 ;i++)
  {
    if(i > 24)
    {
      coin[i] = min(coin[i-1] +1 , coin[i-10]+1);
      coin[i] = min(coin[i],coin[i-25]+1);
    }
    else if(i > 9)
    {
      coin[i] = min(coin[i-10]+1,coin[i-1]+1);
    }
    else
    {
      coin[i] = i;
    }
  }
  cin >> n;
  for(int i =  0 ; i < n ; i++)
  {
    cin >> t;
    sol(t);
  }

  

}