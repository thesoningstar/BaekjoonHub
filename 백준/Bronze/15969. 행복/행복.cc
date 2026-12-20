#include<bits/stdc++.h>

using namespace std;
int arr[1005];
int num;
int main(void)
{
  cin >> num;
  for(int i = 0 ; i < num ; i++)cin>>arr[i];
  
  sort(arr,arr+num);

  cout << arr[num-1]-arr[0];
}