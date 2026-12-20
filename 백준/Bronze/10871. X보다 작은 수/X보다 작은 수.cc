#include<stdio.h>

int a[10000];
int main()
{
	int b;
	int c;
	scanf("%d %d", &b, &c);

	for (int i = 0; i < b; i++)
	{
		scanf("%d ", &a[i]);
		
	}
	for (int i = 0; i < b; i++)
	{
		if (a[i] < c)
		{
			printf("%d ", a[i]);
		}
	}
}