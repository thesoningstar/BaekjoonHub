#include<bits/stdc++.h>
using namespace std;
int N,K,arr[102][2],dp[102][100003];
int main()
{
    cin >> N >> K;
    for(int i=1;i<=N;i++){
        cin >> arr[i][0] >> arr[i][1];
    }
    for(int i=1;i<=N;i++){
        int weight = arr[i][0],val=arr[i][1];
        for(int j=0;j<=K;j++){
            if(j<arr[i][0])dp[i][j]=dp[i-1][j];
            else dp[i][j]=max(dp[i-1][j],dp[i-1][j-weight]+val);
        }
    }
    
    cout << dp[N][K];
}