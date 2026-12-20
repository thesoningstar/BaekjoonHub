#include <iostream>
#include <algorithm>
#define MAX 10000001

using namespace std;
int before[MAX];
int dp[MAX];

int solve(int N){
	dp[1] = 0;
	for (int i = 2; i <= N; i++){
		dp[i] = dp[i - 1] + 1;
		before[i] = i - 1;
		if (i % 3 == 0){
			if (dp[i] > dp[i / 3] + 1){
				dp[i] = dp[i / 3] + 1;
				before[i] = i / 3;
			}	
		}
		if (i % 2 == 0){
			if (dp[i] > dp[i / 2] + 1){
				dp[i] = dp[i / 2] + 1;
				before[i] = i / 2;
			}
			
		}
	}
	return dp[N];
}

int main(void){
	int  X;
	cin >> X;
	cout << solve(X) << '\n';
	while (X){
		cout << X << " ";
		X = before[X];
	}

	return 0;
}