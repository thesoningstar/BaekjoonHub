#include <stdio.h>
#include <iostream>
#include <algorithm>
using namespace std;
int n;
int num[100001];
int big;
int dp[100001];
void sol()
{
    dp[0] = num[0];
    big = num[0];
    for (int i = 1; i < n; i++)
    {
        dp[i] = max(num[i] + dp[i - 1],num[i]);
        big = max(dp[i],big);

    }
    printf("%d", big);
}
int main(void)
{
    cin >> n;
    for (int i = 0; i < n; i++)
    {
        cin >> num[i];
    }
    sol();
}
