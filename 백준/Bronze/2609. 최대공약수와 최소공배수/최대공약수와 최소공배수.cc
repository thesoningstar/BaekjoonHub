#include<stdio.h>

int main(void)
{
	int a ;
	int c ;
	
	int x ;
	
	scanf("%d %d", &a, &c);
	
		if (a > c)
		{
			for (int j = 1; j <= c; j++)
			{
				if ((a % j) == 0 && (c%j) == 0)
				{
					 x = j;
				}
			}
		}
		else if (a < c)
		{
			for (int j = 1; j <= a; j++)
			{
				if ((a % j) == 0 && (c%j) == 0)
				{
					 x = j;
				}
			}
		}
		else
		{
			 x = a;
		}
		printf("%d\n%d ", x, (a/x) * (c/x)*x);
	}
	
