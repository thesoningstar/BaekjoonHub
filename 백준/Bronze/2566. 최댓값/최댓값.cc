#include<stdio.h>


int a[10][10];
int main()
{
	int flag = 0;
	int flagck = 1;
	int ff=1;
	for (int j = 1; j <= 9; j++)
	{
		for (int i = 1; i <= 9; i++)
		{
			scanf("%d", &a[j][i]);
		}
	}
	for (int j = 1; j <= 9; j++)
	{
		for (int i = 1; i <= 9; i++)
		{
			if (flag < a[j][i])
			{
				flag = a[j][i];
				flagck = i;
				ff = j;

			}
		}
	}
	printf("%d\n%d %d", flag, ff,flagck);
}