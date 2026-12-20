#include <bits/stdc++.h>
using namespace std;
int arr[10007];
int n;
int main() {
  cin >> n;
  for(int i = 0 ; i < n ; i++){
      int temp;
      scanf("%d",&temp);
      arr[temp]++;
  }
  for(int i = 0 ; i < 10001 ; i++){
    for(int j = 0 ; j < arr[i]; j++){

      printf("%d\n",i);

    }
  }
}