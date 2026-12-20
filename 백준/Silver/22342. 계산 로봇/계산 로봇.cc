#include <iostream>
#include <stdio.h>
#define MAX 2003
using namespace std;


int m,n;
int arr[MAX][MAX];

int sol;
int main(){
  cin >> m >> n ;
  for(int i = 1 ; i <= m ; i++)
    for(int j = 1 ; j <= n ; j++ )
      scanf("%1d",&arr[i][j]);
  
  int big = 0;
  if(n == 2)for(int i = 1; i <= m ; i++)sol = max(sol,arr[i][1]);

  for(int i = 2 ; i<n; i++){
    for(int j = 1; j<= m ; j++){
      big = 0;
      for(int k = -1 ; k <= 1 ; k++)big = max(big,arr[j+k][i-1]);
      arr[j][i] = big + arr[j][i];
      sol = max(sol,arr[j][i]);
     
    }
  }
  cout << sol;
}