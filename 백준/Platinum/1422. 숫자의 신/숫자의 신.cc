#include <bits/stdc++.h>
using namespace std;
int n,k;
vector<string>v;


bool compare(string a, string b){
  return a+b > b+a;
}
//길이가 가장 긴 것 중에서 
int main() {
  string f ="";
  cin >> n >> k;
  for(int i = 0 ; i < n ; i++){
    string temp;
    cin >> temp;
    if(f.size()<=temp.size())
    {
      if(f.size()==temp.size()){
        if(f<temp)f=temp;
      }
      else{
          f = temp;
        }
      }
    v.push_back(temp);
  }

  sort(v.begin(),v.end(),compare);
  int cnt = k-n;
  for(auto i : v){
    cout<<i;
    if(i == f&&cnt!=0){while(cnt--)cout<<f;f="";}
  }
}