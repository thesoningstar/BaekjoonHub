#include<stdio.h>

int main(void)
{
	int a[1000] = { 0 };
	int c[1000] = {0};
	int b = 0;
	int x[1000] = {0};
	scanf("%d",&b);
	for (int i = 1; i <= b; i++)
	{
		scanf("%d %d", &a[i], &c[i]);
	}
	for (int i = 1; i <= b; i++)
	{
		if (a[i] > c[i])
		{
			for (int j = 1; j <= c[i]; j++)
			{
				if ((a[i] % j) == 0 && (c[i]%j) == 0)
				{
					 x[i] = j;
				}
			}
		}
		else if (a[i] < c[i])
		{
			for (int j = 1; j <= a[i]; j++)
			{
				if ((a[i] % j) == 0 && (c[i]%j) == 0)
				{
					 x[i] = j;
				}
			}
		}
		else
		{
			 x[i] = a[i];
		}
		printf("%d \n",  (a[i]/x[i]) * (c[i]/x[i])*x[i]);
	}
	
}