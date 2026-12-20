#include<stdio.h>


int a[10];
int main()
{
	int flag = 1;
	int flagck = 1;
	for (int i = 1; i <= 9; i++)
	{
		scanf("%d", &a[i]);
	}
	for (int i = 1; i <= 9; i++)
	{
		if (flag < a[i])
		{
			flag = a[i];
			flagck = i;
		}
	}
	printf("%d\n%d", flag, flagck);
}