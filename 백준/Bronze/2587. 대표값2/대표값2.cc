#include<stdio.h>

int a[100];
int main()
{
	int pog = 0;
	int flag = 0;
	for (int i = 1; i <= 5; i++)
	{
		scanf("%d", &a[i]);
		pog = pog + a[i];
	}
	for (int i = 1; i <= 3; i++)
	{
		for (int j = i + 1; j <= 5; j++)
		{
			if (a[i] > a[j])
			{
				flag = a[i];
				a[i] = a[j];
				a[j] = flag;

			}
		}

	}
	printf("%d\n%d", (pog / 5), a[3]);
}