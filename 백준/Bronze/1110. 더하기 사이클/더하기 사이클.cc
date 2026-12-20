#include<stdio.h>


int main(void)
{

	int num = 0;
	scanf("%d", &num);
	int check =0 ;
	int cnt = 0;
	if (num < 10)
	{
		num = num * 10 + num;
	}
	check = num ;
	while (1)
	{
			
		num = (num % 10) * 10 + (num / 10 + num % 10) % 10;
		cnt++;
		if (num == check)
		{
			break;
		}
		
	}
	printf("%d\n", cnt);

	}
