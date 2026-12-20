#include<bits/stdc++.h>

using namespace std;

const int MAX_N = 1e4+4;
const int MOD = 1e9+7;
int dp[MAX_N][5];

int f(int idx, int x)
{
    return (idx < 0 ? 0 : dp[idx][x]);
}

int add(int dest, int src){
    return (dest+src)%MOD;
}

void init()
{
    dp[0][4] = 1;
    for(int i=1; i<MAX_N; i++){
        for(int j=0; j<5; j++){

            int& ret = dp[i][j];
            if(j == 0) {
                ret = f(i-2, 4);
                ret = add(ret, f(i-2, 1));
                ret = add(ret, f(i-2, 2));
            }

            else if(j == 1)
                ret = f(i-1, 0);
            
            else if(j == 2)
                ret = f(i-2, 3);

            else if(j == 3){
                ret = f(i-1, 4);
                ret = add(ret, f(i-1, 2));
            }

            else{
                ret = f(i-3, 4);
                ret = add(ret, f(i-1, 0));
                ret = add(ret, f(i-1, 0));
            }
        }
    }
}

int main()
{
    ios_base::sync_with_stdio(0), cin.tie(0);

    init();

    int TC;
    cin >> TC;

    while(TC--){
        int x;
        cin >> x;
        cout << dp[x][4] << '\n';
    }

    return 0;
}