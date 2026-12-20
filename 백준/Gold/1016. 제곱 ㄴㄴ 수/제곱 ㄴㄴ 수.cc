#include <bits/stdc++.h>
#define  MAX  1000005
using namespace std;
typedef long long ll;
ll small, big;
bool dp[MAX];
int main(){
    ios_base::sync_with_stdio(false); cout.tie(NULL); cin.tie(NULL);
cin >> small >> big;
ll cnt = big-small+1;
ll check = 0LL; 
for(ll i=2; i*i<=big; ++i){
	ll f = i*i; // 제곱수
	ll q =  small/f; // 몫
	if(q*f<small) q++;
	while(1){
		ll curr = q*f;
		if(curr>big) break;
		int diff = (int)(curr-small);
		if(dp[diff]) { // 중복확인
			q++;
			continue;
		}
		
		check++;
		dp[diff] = true;
	}
}
cout << cnt - check << '\n';
return 0;
}