#include <iostream>
using namespace std;
void hanoi_move(int n ,int s ,int t,int pass){
    if(n == 1) cout << s << " " << t << "\n";
    else{
      hanoi_move(n-1,s,pass ,t);
      cout << s << " " << t<<"\n";
      hanoi_move(n-1,pass,t,s);
    }
  }
int main() {
  int num;
  cin >> num;
  cout << (1<<num) -1 << "\n";
  hanoi_move(num,1,3,2);
}