#include<bits/stdc++.h>

using namespace std;
int N,M;

int main(){
  cin >> N >> M;
  vector<int>graph[N+2];
  vector<int>dree(N+2);
  for(int i = 0 ; i  < M ; i++) {
    int a,b;
    cin >> a >> b;
    dree[b]++;
    graph[a].push_back(b);
  } 
  queue<int>q;
  for(int i = 1; i <= N ; i++)
  {
    if(dree[i] == 0){
      q.push(i);

    }
  }


  while(!q.empty()){
    int temp = q.front();
    q.pop();
    printf("%d ",temp);
    for(auto i : graph[temp]){
        dree[i]--;
        if(dree[i] == 0){
          q.push(i);
        }
      } 
    }
}