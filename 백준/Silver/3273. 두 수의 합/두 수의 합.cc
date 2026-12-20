#include <iostream>
#include <algorithm>
#include <vector>

using namespace std;
vector<int>v;
int n,s,e,cnt,x,result;

void init(){
  cin >> n;
  for(int i = 0 ;i < n ; i++){
    int temp; cin >> temp;
    v.push_back(temp);
  }
  sort(v.begin(),v.end());
  cin >> x;
}
int Two_Pointer(){
  s = 0;
  e = n-1;
  while(s < e){
    int temp = v[s] + v[e];
    if(temp == x){
      cnt++;
    }
    if(temp <= x){
      s++;
    }
    else{
      e--;
    }
  }
  return cnt;
  
}
int main(){
  init();  
  result = Two_Pointer();
  cout << result;
  
}