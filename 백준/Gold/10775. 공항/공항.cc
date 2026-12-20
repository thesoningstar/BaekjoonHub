#include<bits/stdc++.h>

using namespace std;
int parent[100004];
int G,P;
int k;
int cnt;
int find(int x){
  if(parent[x]==x)return x;
  return parent[x] = find(parent[x]);
} 

void Union(int t){
  t = find(t);
  parent[t] = t-1;
}

int main(void){
  cin >> G;
  cin >> P;
  for(int i = 0 ; i < G+1; i++)parent[i] = i;
  bool s = true;
  while(P--){
    int temp;
    cin >> temp;
    if(find(temp) != 0 && s){
      Union(temp);
      cnt++;
    }
    else{
      s = false;
    }
  }
  cout << cnt;
}