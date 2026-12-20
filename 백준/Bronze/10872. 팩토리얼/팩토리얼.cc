#include <iostream>


using namespace std;

int Factorial_recursive(int x){
  if(x== 1 || x == 0)return 1;

  return x * Factorial_recursive(x-1);
}
int main(){
  int n;
  cin>> n;
  
  cout << Factorial_recursive(n);
}