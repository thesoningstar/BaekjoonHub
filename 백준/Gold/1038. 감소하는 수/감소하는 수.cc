#include<bits/stdc++.h>

using namespace std;
// 각 자리의 수가 감소한다면 그 수는 감소하는 수이다
// 0은 0번째 감소하는 수이고 1은 1번째 감소하는 수이다.
// n 을 입력받아 n 번째 감소한는 수를 출력하시오 
// 단 n번째 감소하는 수가 없다면 -1 을 출력!!

///////// 변수 생성 ///////
int n;
int dp[10];
int target_num;
int cnt;
vector<long long int>V;
void Make_Decreasing_Number(long long int num,int n){
  V.push_back(num);
  if(n== 0 && num == 0) return;
  if(num > 9876543210)return;
  for(int i = 0 ; i < n ; i++){
    Make_Decreasing_Number(num*10+i,i);
    cnt++;
  }

}
int main(void){
    cin >> n;
    Make_Decreasing_Number(0,10);
    sort(V.begin(),V.end()+1);

    if(V.size()-2 < n) cout<<-1;
    else cout << V[n+2];
}