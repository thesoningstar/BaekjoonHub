#include <iostream>
#include <bits/stdc++.h>
#define MOD 1000000000

using namespace std;

vector<pair<int,pair<int,int>>>graph;
int u,v;
long long int maxcost;
long long int cost_sum;
long long int parent[100003];
long long int Rank[100003];
long long int cnt = 0;
bool compare(pair<int,pair<int,int>> a  , pair<int,pair<int,int>> b){
  return a.first > b.first;
}
int Find(int x){
  if(parent[x] == x )return x;
  return parent[x] = Find(parent[x]);
}
long long int Union(int x , int y){
  x = Find(x);
  y = Find(y);
  if(x == y )return 0;
  cnt++;
  long long int temp = Rank[x] * Rank[y];
  if(Rank[x] > Rank[y]){
    parent[y] = x;
    Rank[x]+= Rank[y];
  }
  else{
    parent[x] = y;
    Rank[y] += Rank[x];
  }
  return temp;
}
void init(){
  cin >> u >> v;
  for(int i = 0 ; i < u+1 ; i++){
    parent[i] = i ;
    Rank[i] = 1;
  }
  for(int i = 0; i < v; i++){
    int a,b,c;
    cin >> a >> b >> c;
    maxcost+=c;
    graph.push_back(make_pair(c,make_pair(a,b)));
  }
  sort(graph.begin(),graph.end(),compare);
}

long long int Find_All_Cost_Sum(){
  for(auto i : graph){
    cost_sum += Union(i.second.first , i.second.second)*maxcost%MOD;
    maxcost-=i.first;
  }
  return cost_sum;
}

int main() {
  init();
  cout <<Find_All_Cost_Sum()%MOD;
}