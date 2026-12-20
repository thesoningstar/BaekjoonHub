#include <bits/stdc++.h>
using namespace std;
int n;
int arr[20005];
int rep_num;
int sum;
int small=987654321;
void sol()
{
  for(int i = 0 ; i < n ; i++){
    sum = 0;
    for(int j = 0 ;j < n; j++){
      if(i == j)continue;
      sum += abs(arr[j] - arr[i]); 
    }
    if(sum < small){
      small = sum;
      rep_num = arr[i];
    }
  }
}
int main() {
  cin >> n ;
  for(int i = 0 ; i < n ; i++)
  {
    cin>> arr[i];
  }
  sort(arr,arr+n);
  sol();
  cout << rep_num;
}