#include <iostream>
using namespace std;
int n;
void drow_star(int n,int m , int k){
  if((n/k)%3 == 1 && (m/k)%3 ==1 )cout << " ";
  else{
      if(k / 3 ==0)cout << "*";
      else drow_star(n,m,k/3);
  }

}
int main() {
  cin >> n;
  for(int i = 0 ; i < n ; i++){
    for(int j = 0 ; j < n ; j++){
      drow_star(i,j,n);
    }
    cout << "\n";
  }
}