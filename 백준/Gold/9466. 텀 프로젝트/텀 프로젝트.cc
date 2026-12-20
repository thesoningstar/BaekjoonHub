#include<bits/stdc++.h>

using namespace std;

vector<int>team;
int check[100004];
bool runing[100004];
int n ;
int meet_cnt;
void dfs(int k, int cnt){

  if(runing[k])meet_cnt += cnt - check[k];
  if(check[k]) return;

  check[k] = cnt;
  runing[k] = true;
  dfs(team[k],cnt+1);
  runing[k] = false;
}

int T;
int main(){
  cin >>T;
  while(T--){
    cin >> n;
    meet_cnt = 0;
    team.push_back(0);
    for(int i =  0 ; i < n ; i++){
      int temp;
      cin >> temp;
      team.push_back(temp);
      
    }
    for(int i = 1 ; i <= n ; i++){
      if(check[i])continue;
      dfs(i,1);
    }
    cout << n - meet_cnt<<"\n";
    memset(check,0,100003*sizeof(int));
    memset(runing,0,100003*sizeof(bool));
    team.clear();
  }
}