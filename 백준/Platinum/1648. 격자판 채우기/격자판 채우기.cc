//
//  main.cpp
//  1648_격자판_채우기
//
//  Created by 손현준 on 2022/08/06.
//

#include <iostream>
#include <cstring>
using namespace std;

int dp[14*14][1<<14];
int n , m;
int go(int num , int state){
    if(num == n*m  && state == 0){
        return 1;
    }
    if(num >= n*m){
        return 0;
    }
    if(dp[num][state] >= 0 )return dp[num][state];
    int &ans = dp[num][state];
    ans = 0;
    if(state &1){
        ans += go(num+1,(state>>1));
    }
    else{
        ans += go(num+1 , (state>>1)|(1<<(m-1)));
        if((num%m) != (m-1)&& ((state&2) == 0)){
            ans +=go(num+2 ,(state)>>2);
        }
        }
    ans %= 9901;
    return ans;
}

int main(int argc, const char * argv[]) {
    cin >> n >> m;
    memset(dp,-1,sizeof(dp));
    cout << go(0,0)<<'\n';
    return 0;
}
