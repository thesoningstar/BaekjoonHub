#include<stdio.h>

int iec[10000000];

void sol(int n)
{
	int min_1= 1000000000;
	int min_2 = 1000000000;
	for (int i = 0; i < n; i++)
	{
		if (iec[i] == -1)
		{
			for (int j = i+1; j < n; j++)
			{
				if (min_2 > iec[j])
				{
					min_2 = iec[j];
					
				
				}
				if (j == n - 1)
				{
					printf("%d\n", min_1 + min_2);
					return;
				}
			}
		}
		if (min_1 > iec[i])
		{
			min_1 = iec[i];
		}
		
	}
}

int main(void)
{
	int n;

	scanf("%d", &n);

	for (int i = 0; i < n; i++)
	{
		scanf("%d", iec + i);
	}
	sol(n);
}