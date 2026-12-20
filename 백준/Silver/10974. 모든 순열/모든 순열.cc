#include <bits/stdc++.h>
using namespace std;
void swap(int &a, int &b){
  int temp = a;
  a = b;
  b = temp;
  return;
}

bool next_permutation(int *a, int n){
  int i = n-1;
  while(i > 0 && a[i-1] >= a[i]) i-= 1;
  //내림차순의 여부를 판단 
  int j = n-1;
  while(a[j] <= a[i-1]) j-=1;
  swap(a[i-1],a[j]);
  j = n-1;
  while(i<j){
    swap(a[i],a[j]);
    i+=1; j-=1;
  }
  return true;
}
int arr[5] = {1,2,3,4};
int main() {
  int n;
  cin >> n;
  vector<int>a(n);
  for(int i = 0; i < n ; i++){
    a[i] = i+1;
  }
  do{
    for(int i = 0 ; i< n ; i++){
      cout << a[i]<<" ";
    }
    cout <<"\n";
  }
  while(next_permutation(a.begin(),a.end()));

}