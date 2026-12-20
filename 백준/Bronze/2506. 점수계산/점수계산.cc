#include<stdio.h>
int a[100];

int main()
{
	int num;
	int cnt = 1;
	int k = 0;
	scanf("%d", &num);
	for (int i = 1; i <= num; i++)
	{
		scanf("%d", &a[i]);
	}
	for (int i = 1; i <= num; i++)
	{
		if (a[i] == 1)
		{
			k = k + cnt;
			cnt++;
		}
		else
		{
			cnt = 1;
		}
	}
	printf("%d", k);

	
}