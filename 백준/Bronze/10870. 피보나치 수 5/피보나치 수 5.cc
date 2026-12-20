#include <iostream>
using namespace std;
int Pibonacci_recursive(int n){
  if(n == 0 )return 0;
  if(n == 1 || n == 2) return 1;

  return Pibonacci_recursive(n-1) + Pibonacci_recursive(n-2);
}
int main() {
  int n ;
  cin >> n;
  cout << Pibonacci_recursive(n);
}