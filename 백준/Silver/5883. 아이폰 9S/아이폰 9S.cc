#include<iostream>
#include<stdio.h>
#include<queue>
#include<algorithm>
using namespace std;
int arr[1005];
int check[1000004];
int N;
int cnt;
int big;
queue<int>q;
void sol()
{
	int temp;
	int cur = arr[0];
	while (!q.empty())
	{
		temp = q.front();
		q.pop();
		for (int i = 1; i < N; i++)
		{
			if (arr[i] == temp)
			{
				continue;
			}
			if (arr[i] == cur)
			{
				cnt++;
			}
			else
			{
				big = max(big, cnt);
				cur = arr[i];
				cnt = 0;
			}
		}
	}
	cout << big+1;
}
int main(void)
{
	cin >> N;
	for (int i = 0; i < N; i++)
	{
		cin >> arr[i];
		if (check[arr[i]] == 0)
		{
			q.push(arr[i]);
			check[arr[i]] = 1;
		}
	}
	sol();

}
