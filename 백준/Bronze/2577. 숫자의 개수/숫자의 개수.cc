#include<stdio.h>
int numcnt[10];


int main(void)
{
	int a, b, c;

	scanf("%d %d %d", &a, &b, &c);
	
	a = a * b * c;

	while (!(a < 1))
	{
		numcnt[a % 10]++;
		a = a / 10;
	}

	for (int i = 0; i < 10; i++)
	{
		printf("%d\n", numcnt[i]);
	}
}