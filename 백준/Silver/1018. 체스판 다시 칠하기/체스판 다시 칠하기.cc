#include<stdio.h>
#include<iostream>
#include<algorithm>

int cnt ;
int small = 64;
using namespace std;
int n, m;
char str[55][55];

void sol(int x, int y)
{	
	cnt = 0;
	for (int i = x; i < x + 8; i++)
	{
		for (int j = y; j < y + 8; j++)
		{
			if ((i + j) % 2 == 1 && str[i][j] != 'B')
			{
				cnt++;
			}
			if ((i + j) % 2 == 0 && str[i][j] != 'W')
			{
				cnt++;

			}
		}
	}
	if (cnt > 32)
	{
		cnt = 64 - cnt;
	}


	small = min(cnt, small);
}

int main()
{
	cin >> n >> m;
	for (int i = 0; i < n; i++)
	{
		for (int j = 0; j < m; j++)
		{
			cin >> str[i][j];
		}
	}

	for (int i = 0; i <= n - 8; i++)
	{
		for (int j = 0; j <= m - 8; j++)
		{
			sol(i, j);
		}
	}
	cout << small;
}