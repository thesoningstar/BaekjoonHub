#include<stdio.h>


int a[3];
int main()
{
	
	int k=1;
	scanf("%d %d %d", &a[1] ,&a[2],&a[3]);
	if (a[1] == a[2] && a[2] == a[3])
	{
		k = 10000 + (a[1]) * 1000;
	}
	else if (a[1] == a[2] || a[2] == a[3] || a[1] == a[3])
	{
		if (a[1] == a[2])
		{
			k = 1000 + a[1] * 100;
		}
		else if (a[2]==a[3])
		{
			k = 1000 + a[2] * 100;
		}
		else
		{
			k = 1000 + a[3] * 100;
		}
	}
	else
	{
		for (int i = 1; i <= 3; i++)
		{
			if (a[i] > k)
			{
				k = a[i];
			}
		}
		k= k * 100;
	}
	printf("%d\n", k);
}