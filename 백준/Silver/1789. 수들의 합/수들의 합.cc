#include<stdio.h>

int main()
{
	long long int b = 0;
	long long int a;
	long long int cnt = 0;
	scanf("%d", &a);

	for (long long int i = 1; b <= a; i++)
	{
		b = b + i;
		cnt++;
		
	}
	printf("%d\n", cnt - 1);
}



	
	

