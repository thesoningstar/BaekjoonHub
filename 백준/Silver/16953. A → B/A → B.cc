#include<bits/stdc++.h>
// hahahahah
using namespace std;
typedef long long ll;
ll a,b;

//입력받아 해당 값을 반환
int find_a_to_b(){
  queue<pair<ll,ll>>q;
  q.push({a,0});
  while(!q.empty()){
    auto temp = q.front();
    q.pop();
    if(temp.first == b)return temp.second+1;
    if(temp.first *2 <= b)q.push({temp.first*2,temp.second+1});
    if(temp.first*10+1 <= b)q.push({temp.first*10+1,temp.second+1});
  }
  return -1;
}
int main() {
  
  cin >> a >>b;

  cout << find_a_to_b();
  
}