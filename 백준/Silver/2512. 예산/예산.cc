#include <bits/stdc++.h>
using namespace std;
vector<long long int>v;
long long int n;
long long int budget;
long long int big_sum;
int budget_binary_search(){
  long long int h = budget;
  long long int r = 1;

  long long int ans = 0;
  while(r<=h){
    long long int sum = 0;
    long long int m = (h+r)/2; 
    for(auto i : v){
      if(i  > m)sum += m;
      else sum += i;
    }
    if(sum<=budget){
      ans = m;
      r = m+1;
    }
    else{
      h = m-1;
    }
  }
  return ans;
}
long long int max_budget;
void input(){
  cin >> n;
  for(long long int i = 0 ; i < n; i++){
    long long int temp;
    cin >> temp;
    v.push_back(temp);
    big_sum +=temp;
    max_budget = max(max_budget,temp);
  }
  cin >> budget;
}
int main() {
  input();
  if(budget>= big_sum){
    cout << max_budget;
  }
  else{
    cout << budget_binary_search();
  }
} 