#include <bits/stdc++.h>
using namespace std;

int N,M,R;
int robot[1000005];
int dp[2000005];
int big;
int sum;

int main() {
  cin>> N;
  cin >> R >> M;
  for(int i = 0 ; i< N;i++ )cin >> robot[i];

  sort(robot,robot+N);
  robot[N] = robot[0]+M;
  for(int i = 0 ; i< N ; i++)dp[i] = dp[i+N] = robot[i+1] - robot[i] - R*2;

  for(int i = 0 ; i < 2*N -1; i++)
  {
    sum+= dp[i];
    if(sum<0)sum = 0;
    big = max(big,sum);
  }
  cout << (big+1)/2;
}
/*
solved)
1. 이동 거리의 최댓값의 최소 !! !
2 . 최댓값의 최소를 구하기 위해서는 각 로봇들 사이에서 
감시가 되지 않는 구간의 길이를 구해야
3. 두 로봇의 거리가 2R로 좁혀진다면 그 구간에서 감시 할 수 있게됨 .
원점을 기준으로 각 로봇을 b1 , b2 , ….. bi 로 묶고 	2R - ( b(i+1) - b(i))   각 사이 거리를  저장.
저장된 각 사이거리를 좁히는 방법은 각 로봇이 양쪽으로 필요한 칸씩  이동하면 가능 !
4. 만약 연속으로 음수인 구간이 나온다면 ??
5. 로봇의 거리가 연속으로 음수가 나온다면 마지막 로봇이 움직여야 하는 거리가 늘어나게됨 
*/