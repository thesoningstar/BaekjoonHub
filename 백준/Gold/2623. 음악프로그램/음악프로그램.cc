#include<bits/stdc++.h>
using namespace std;
// 첫째 줄에는 가수의 수 N과 보조 PD의 수 M이 주어진다. 가수는 번호 1, 2,…,N 으로 표시한다. 둘째 줄부터 각 보조 PD가 정한 순서들이 한 줄에 하나씩 나온다. 각 줄의 맨 앞에는 보조 PD가 담당한 가수의 수가 나오고, 그 뒤로는 그 가수들의 순서가 나온다. N은 1이상 1,000이하의 정수이고, M은 1이상 100이하의 정수이다.
int n,m;
int degree[1002];
int c[1002];
int runing[1002];
vector<vector<int>>v(1002);
queue<int>q;
// 정렬이 불가능 하다는 건 바로 싸이클 ?? 
void topological_sorting(int k){
  if(runing[k]){
    cout << 0;exit(0);
  }
  if(c[k]) return;
  c[k] = true;
  runing[k] = true;

  for(auto i : v[k]){
    topological_sorting(i);
  }
  runing[k]= false;
  q.push(k);
}
void init(){
    cin >> n >> m;
  for(int i = 0 ; i < m; i++){
    int temp;
    cin >> temp;
    int f = 0;
    for(int j = 0 ; j < temp; j++){
      int k =0;
      cin >> k;
      if(j==0) f = k;
      else{
        v[k].push_back(f);
        degree[f]++;
        f = k;
      }
    }
  }
}
int main() {
  init();
  for(int i = 1; i <= n ; i++ ){
    if(!degree[i])topological_sorting(i);
  }
  if(q.size()==0) cout << 0;
  while(q.size()){
    cout << q.front()<<"\n";
    q.pop();
  }
} 