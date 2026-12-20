#include<stdio.h>

int main()
{
	int a;
	int b[50];
	int flag = 2;
	int flag2 = 1000000;
	scanf("%d", &a);
	for (int i = 1; i <=a; i++)
	{
		scanf("%d", &b[i]);
	}
	for (int i = 1; i <= a; i++)
	{
		if (b[i] >= flag)
		{
			flag = b[i];
		}
		if (b[i] <= flag2)
		{
			flag2 = b[i];
		}
	}
	printf("%d", flag * flag2);

}