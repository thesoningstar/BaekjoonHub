#include<stdio.h>
int k[11];
int o;
int main(void)
{
	int a;
	int b=0;
		scanf("%d",&a);
		int i = 1;
		while (1)
		{
			 k[i]= a%10;
			a = a / 10;
			i++;
			if (a < 1)
			{
				break;
			}
		}
		b = i;
		for (i = 1; i <= b-1 ; i++)
		{
			for (int j = i+1; j <= b; j++)
			{
				if (k[i] < k[j])
				{
					 o=k[i];
					 k[i] = k[j];
					 k[j] = o;

				}
			}
			}
		for (i = 1; i <b; i++)
		{
			printf("%d",k[i]);
		}
}