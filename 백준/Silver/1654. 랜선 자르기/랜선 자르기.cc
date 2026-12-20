#include<bits/stdc++.h>

using namespace std;

vector<long long int>v;
long long int k,n,big;
void input(){
  cin >> k >> n;
  for(long long int i = 0 ; i < k ; i++){
    long long int temp;
    cin  >> temp;
    v.push_back(temp);
    big = max(big,temp);
  }
}
long long int binary_search(){
   long long int h = big;
   long long int r = 1;
   long long int ans = 0;
   while(r<=h){
     long long int sum = 0;
     long long int m =  (h+r)/2;
      for(auto i:v){
          sum+= i/m;
      }
      if(sum>= n){
        ans = m;
        r = m+1;
      }
      else{
        h = m - 1;
      }
   } 
   return ans;
}
int main() {
  input();
  cout << binary_search();
} 