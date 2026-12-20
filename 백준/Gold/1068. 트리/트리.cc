#include<bits/stdc++.h>
#define MAX 55
using namespace std;

vector<int>V[MAX];
int n,k,root;

int find_reef(int node){
    int cnt = 0;
    for(auto i:V[node]){
        if(i==k)continue;
        cnt += find_reef(i);
    }
    return (cnt == 0)? 1: cnt;
}


void init(){
  cin >> n;
  for(int i = 0; i < n; i++ ){
    int temp = 0;
    cin >> temp;
    if(temp == -1)root = i;
    else V[temp].push_back(i);
  }
}

void sol(){
  cin >> k;
  if(k == root)cout << 0;
  else cout << find_reef(root);
  
}
int main() {
  init();
  sol();
}