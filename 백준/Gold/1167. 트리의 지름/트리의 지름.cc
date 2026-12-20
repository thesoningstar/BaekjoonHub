#include<bits/stdc++.h>
#define MAX 100003
using namespace std;

vector<pair<int,int>>v[MAX];
int n,maximum,target1;
bool c[MAX];

void init(){
  cin >>n;
  for(int i = 0 ; i < n ; i++){
    int k;
    cin >> k;
    int f = 1;
    while(1){
      int temp;
      cin >> temp;
      if(temp == -1) break;
      int temp2;
      cin >> temp2;
      v[k].push_back(make_pair(temp,temp2));
    }
  }
}

void DFS(int node,int wight){
  c[node] = true;
  for(auto i : v[node]){
    if(c[i.first])continue;
    DFS(i.first, i.second + wight);
  }
  if(maximum<wight){
    maximum = wight;
    target1 = node;
  }
  c[node] = false;
}

int main() {
  init();
  DFS(1,0);
  DFS(target1,0);
  cout << maximum;
}