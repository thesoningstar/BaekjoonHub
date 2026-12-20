#include<bits/stdc++.h>
using namespace std;
long long int a,cnt,num;
int main(void)
{
	cin >> a;
	num = 1;
	if (a == 1) { cout << 1; return 0; }
	while (a > num)
	{
		num += 6 * cnt;
		cnt++;
	}
	cout << cnt;
}