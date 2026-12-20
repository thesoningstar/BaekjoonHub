//
//  main.cpp
//  1562_계단 수
//
//  Created by 손현준 on 2022/08/04.
//

#include <iostream>


using namespace std;

long long dp[101][10][1<<10];
const long long mod = 1000000000LL;

int main(int argc, const char * argv[]) {
    int n;
    cin >> n;
    for (int i = 1 ; i <=9; i++){
        dp[1][i][1<<i] = 1;
    }
    for(int i = 1 ; i <= n-1 ;i++){
        for(int j = 0; j <=9; j++){
            for (int k = 0; k <(1<<10);k++){
                if(dp[i][j][k]==0)continue;

                if(j+1 <= 9){
                    dp[i+1][j+1][k|(1<<(j+1))]+= dp[i][j][k];
                    dp[i+1][j+1][k|(1<<(j+1))] %= mod;
                }
                if(j-1 >= 0){
                    dp[i+1][j-1][k|(1<<(j-1))] += dp[i][j][k];
                    dp[i+1][j-1][k|(1<<(j-1))] %= mod;
                }
            }
        }
    }
    long long ans = 0;
    for (int i = 0 ; i <= 9 ; i++){
        ans += dp[n][i][(1<<10)-1];
        ans %= mod;
    }
    cout << ans;
}
