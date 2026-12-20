#include <iostream>
using namespace std;
int n , k;
int prefix[100100];
int big = -2100000000;
int main() {
  cin >> n >> k;
  for(int i = 1; i <= n; i++){
    int temp;
    cin >> temp;
    prefix[i] = prefix[i-1] + temp;
  }
  for(int i = k ; i <=n; i++){
    int temp;
    temp = prefix[i] - prefix[i-k];
    big = max(big,temp);

  }
  cout << big;

}