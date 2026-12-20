#include <iostream>
#include<vector>
using namespace std;

const int MAX = 500001;
int N,query;
//i의 값읜 2의 i승의 합성합수의 값.
int sparse_table[20][MAX];

void make_sparse_table(){
  for(int i = 2 ; i <=19; i++){
      for(int j = 1 ; j<= N; j++){
        sparse_table[i][j] = sparse_table[i-1][sparse_table[i-1][j]];
      }
  }
}

int composite_funcsion(int n,int x){
  for(int i = 0; i <= 19; i++){
    if(n & 1<<i){
      x = sparse_table[i+1][x];
    }
  }
  return x;
}
int main() {
  cin.tie(0);
  cout.tie(0);
  ios_base::sync_with_stdio(0);
  cin >> N;
  for(int i = 1; i <= N ; i++){
    int temp;
    cin  >> temp;
    sparse_table[1][i] = temp;
  }
 make_sparse_table(); 
  cin >>query;
  while(query--){
    int a , b;
    cin >>a >> b;
    cout << composite_funcsion(a,b)<<"\n";
  }
}
