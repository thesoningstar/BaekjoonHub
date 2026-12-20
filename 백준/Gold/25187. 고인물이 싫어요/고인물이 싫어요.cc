#include <bits/stdc++.h>

using namespace std;
const int MAX = 100002;

int N,M,Q;
int parent[MAX];
int state[MAX];
int set_size[MAX];
int find(int x){
  if(parent[x] == x )return x;
  return parent[x] = find(parent[x]);
}

void Union(int x, int y){
  x  = find(x);
  y  = find(y);
  if(x != y ){
    parent[x] = y;
    state[y] += state[x];
    set_size[y] += set_size[x];
  }
}
void init(){
  cin >> N  >> M >> Q;
  for(int i = 1 ; i <= N; i++){
    parent[i] = i;
    set_size[i] = 1;
    int temp;
    cin >> temp;
    state[i] = temp;
    }
  for(int i = 0 ; i < M;i++){
    int a ,b;
    cin >> a >> b;
    Union(a,b);
  }
  for(int i = 0 ; i < Q ; i++){
    int temp;
    cin >> temp;
    temp = find(temp);
    // cout << set_size[temp] << " " <<state[temp]<<"\n";
    if(set_size[temp]-state[temp]<state[temp]){
      cout << "1\n"; 
    }
    else{
      cout << "0\n";
    }
  }
}

int main() {
ios_base::sync_with_stdio(false);cin.tie(NULL);cout.tie(NULL);
  init();
}