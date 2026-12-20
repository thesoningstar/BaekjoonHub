#include<bits/stdc++.h>
using namespace std;

int n; // 수빈의 위치
int k;  // 동생의 위치 
int dp[100005];
struct st{
  int t;
  int m;
};
queue<st>q;
int temp[2];

int sol(){
  q.push({0,n});
  while(!q.empty()){
   
    temp[0] = q.front().t;
    temp[1] = q.front().m;
    if(temp[1] == k) return temp[0];
    q.pop();
    if(temp[1] + 1  < 100005){
    if(dp[temp[1]+1]==0){
      q.push({ temp[0] +1,temp[1]+1 });
      dp[temp[1]+1]  = 1;
    }
    }
    if(temp[1]-1 >= 0){
    if(dp[temp[1]-1]==0){
      q.push({ temp[0] +1, temp[1]-1  });
      dp[temp[1]-1]  = 1;
    }
    }
    if(temp[1]*2 <100005){
      if(dp[temp[1]*2]==0){
        q.push({ temp[0] +1, temp[1]*2});
        dp[temp[1]*2]  = 1;
      }
    }
  }
  return -999;
}

int main() {
  cin >> n  >> k;
  cout << sol();
}