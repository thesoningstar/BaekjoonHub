#include <iostream>
#include<vector>
#include<algorithm>
#include<string>
using namespace std;
int n;
vector<string>v;

bool compare(string a , string b){
  if(a==b) return false;
  
  string k = a + b;
  string k2 = b+a;

  
  if (k > k2) return true;
  else return false;
}

int main() {
  cin >> n;
  int f = 0;
  for (int i = 0 ; i < n ; i++){
    string temp;
    cin >> temp;
    if(temp != "0")f =1;
    v.push_back(temp);
  }
  sort(v.begin(),v.end(),compare);

if(f == 0)cout << "0";
else{
  for(auto i :v){
    cout << i;
    }
  }
}
