#include<bits/stdc++.h>

using namespace std;
int c, n, big;


float sol()
{
	cin >> n;
	int num[1005] = { 0, };
	big = 0;
	int cnt =0 ;
	for (int i = 0; i < n; i++)
	{
		cin >> num[i];
		big += num[i];
	}
	double avg = float(big / n);
	for (int i = 0; i < n; i++)
	{
		cnt += (avg < num[i]);
	}
	return (double(cnt) / n) * 100;

}
int main(void)
{
	cin >> c;
	for (int i = 0; i < c; i++)
	{
		printf("%.3f%%\n", sol());
	}

}