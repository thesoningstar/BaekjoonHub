#include <bits/stdc++.h>
using namespace std;




vector<int>v;
int N,M;
void input(){
  cin>> N >> M;
  for(int i = 0 ; i < N; i++){
    int temp;
    cin >> temp;
    v.push_back(temp);
  }
}
int Lower_bound(){
  int high = 100000*10000;
  int low = 1;
  int ans;
  while (low <= high){
    int cnt= 1;
    int sum = 0;
    int mid = (high+low)/2;
    // cout << mid << " " ;

    for(auto i : v){
      if(i > mid){
        cnt= M+1;
        break;
      }
      if(sum+i > mid){
        sum = 0;
        cnt++;
      }
      sum+=i;
    }
    // cout << mid << " " <<cnt<<"\n";

    if(cnt <= M){
        ans = mid;
        high = mid-1;
    }
    else{
      low = mid+1;
    }
  }
  return ans;
}
int main() {
  input();
  cout << Lower_bound();
} 