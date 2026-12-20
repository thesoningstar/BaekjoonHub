#include<bits/stdc++.h>

using namespace std;
int arr[10000],k,n,cnt;
int main()
{
	cin >> n >> k;
	for (int i = 2; i <= n; i++)
	{
		int t = 1;
		while (i * t <= n) {
			if (!(arr[i * t])) {
				arr[i * t] = 1;
				cnt++;
			
			}
			if (cnt == k) {
				cout << i * t;
				return 0;
			}
			t++;
		}
		
	}
	return 0;
}