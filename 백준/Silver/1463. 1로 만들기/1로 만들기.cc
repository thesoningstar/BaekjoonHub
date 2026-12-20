#include <bits/stdc++.h>
using namespace std;
int num;
int dp[1000003];
struct q2{
  int v;
  int cnt;
};
int BFS(int n)
{
  queue<q2>q;
  q.push({n,0});
  while(!q.empty()){
    int temp = q.front().v;
    int cur = q.front().cnt;
    dp[temp] = 1;
    // cout <<temp << "  ";
    if(temp == 1) return cur;
    q.pop();
    if(temp % 3 == 0){
      if(!dp[temp/3]) q.push({temp/3,cur+1});
    }
    if(temp % 2 == 0){
      if(!dp[temp/2]) q.push({temp/2,cur+1});
    }
    if(!dp[temp -1]) q.push({temp-1,cur+1});
  }

  return 999;
}
int main() {
  cin >> num;
  cout << BFS(num);
}