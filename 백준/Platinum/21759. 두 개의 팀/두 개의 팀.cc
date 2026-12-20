#include<bits/stdc++.h>

typedef long long LL;
using namespace std;

const int LM = 200010;
const LL MIN = -100000000011 * 200000;

int N;
LL score[LM], teama[LM], teamb[LM], gr[LM],ans = MIN;
vector<int> child[200010];
void dfs(int node){
  teama[node] = score[node];
  teamb[node] = MIN;
  priority_queue<LL> stgr;
  for(auto i : child[node]){
    dfs(i);
    if(teama[i]<= 0) teamb[node] = max(teamb[node],gr[i]);
    else{
      teama[node] += teama[i];
      teamb[node] = max(teamb[node],teamb[i]);
    }
    stgr.push(gr[i]);
  }
  ans = max(ans,teama[node]+teamb[node]);
  gr[node] = teama[node];
  if(stgr.size()>0){
    LL t = stgr.top();
    stgr.pop();
    gr[node] = max(gr[node],t);
    if(stgr.size()>0) ans = max(ans, t + stgr.top());
  }
}
int main(){
  int pa;
  cin >> N;
  cin >> score[1] >> pa;
  for(int i = 2; i <= N ; i++){
    cin >> score[i]>>pa;
    child[pa].push_back(i);
  }
  dfs(1);
  cout << ans;
  
}

