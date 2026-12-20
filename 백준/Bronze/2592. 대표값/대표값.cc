#include<stdio.h>

int a[10];
int fal[10];
int k;
int main()
{
	int pog = 0;
	int flag = 0;
	for (int i = 0; i < 10; i++)
	{
		scanf("%d", &a[i]);
		pog = pog + a[i];
	}
	for (int i = 0; i < 9; i++)
	{
		for (int j = i + 1; j <10; j++)
		{
			if (a[i] == a[j])
			{
				fal[i]++;
			}
		}
		if (fal[i] > flag)
		{
			flag = fal[i];
			k = i;
		}
	}

	printf("%d\n%d", (pog / 10), a[k]);
}