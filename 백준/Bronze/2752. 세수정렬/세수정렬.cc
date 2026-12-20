#include<stdio.h>



int main()
{
	int a, b, c;
	scanf("%d %d %d", &a, &b, &c);

	if (a > b && a > c)
	{
		if (b > c)
		{
			printf("%d %d %d", c,b,a);
		}
		else
		{
			printf("%d %d %d", b, c,a );
		}
	}

	if (a < b && b > c)
	{
		if (c > a)
		{
			printf("%d %d %d",a, c,b);
		}
		else
		{
			printf("%d %d %d", c,a,b);
		}
	}

	if (c> b && a < c)
	{
		if (b > a)
		{
			printf("%d %d %d", a, b, c);
		}
		else
		{
			printf("%d %d %d", b,a,c);
		}
	}



}