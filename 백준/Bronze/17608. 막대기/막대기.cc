#include <iostream>
#include <algorithm>
using namespace std;
int N;
int h[101000];
int big;
int cnt = 1;
// 22 12 15  122 190 123 129 33 133 9
int main() {
  cin >> N;
  for(int i = 0 ; i < N ;i++)
  {
    cin >> h[i];
  }
  big = h[N-1];
  for(int i = 0 ; i < N ;i++)
  {
    if(big <h[N-1-i])
    {
      cnt++;
      big = h[N-1-i];
    }
  }
  cout << cnt;
}