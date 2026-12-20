#include <iostream>
using namespace std;

int a,b,c;
int ans;
long long int Find_Squared(int A,int B){
    if(B == 0) return 1;
    long long int temp = Find_Squared(A,B/2);
    long long int result = temp*temp%c;
  if(B%2)result = result*A%c;
  return result;
  }
int main() {
  cin >> a >> b >> c;
  cout << Find_Squared(a,b);
  //제곱 10 의 제곱은 5의 제곱 
  //100제곱은  50제곱 -> 25 제곱 > +1 12 제곱 .....
}