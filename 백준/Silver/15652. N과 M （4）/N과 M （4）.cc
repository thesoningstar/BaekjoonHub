#include <iostream>
using namespace std;
bool c[1000];
int Sequence[1000];
int n, m;
void Make_Sequence(int N , int M , int lenth){
  if(lenth == M){
      for(int i = 0 ; i < M; i++){
        cout << Sequence[i] <<" ";
      }
    cout << "\n";
    return;
  }
  for(int i = 1; i <= n; i++){
    if(i < Sequence[lenth-1])continue;
    Sequence[lenth] = i; 
    Make_Sequence(N+1,M,lenth+1);
  }
}
int main() {
  cin >> n >> m;
  Make_Sequence(1,m,0);
  
 }