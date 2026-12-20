#include <bits/stdc++.h>

using namespace std;
bool compare(int a , int b){
  return abs(a)<abs(b);
}
vector<long long int>v;
vector<long long int>sol_cap(2);
int n;
void input(){
  cin >> n;
  for(int i = 0 ; i < n ; i++){
    int temp;
    cin >> temp;
    v.push_back(temp);
  }
}
pair<int,int>p;
void sol(){
  int big = abs(v[0]+v[1]);
  sol_cap[0] = v[0];
  sol_cap[1] = v[1];
  for(int i = 0 ; i < v.size()-1; i++){
    int temp = abs(v[i] + v[i+1]);
    if(big > temp){
      big = temp;
      sol_cap[0] = v[i];
      sol_cap[1] = v[i+1];
    }
  }
  sort(sol_cap.begin(),sol_cap.end());
}
int main() {
  input();
  sort(v.begin(),v.end(),compare);
  sol();
  cout << sol_cap[0] <<" " << sol_cap[1];
  
} 