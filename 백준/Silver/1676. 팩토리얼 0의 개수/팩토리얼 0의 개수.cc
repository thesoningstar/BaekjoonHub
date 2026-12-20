#include<stdio.h>

int main()
{
	int a;
	int k=0;
	scanf("%d", &a);
	for (int i = 1; i <= a; i++)
	{
		if (i % 5 == 0)
		{
			k++;
			if (i % 25 ==0)
			{
				k++;
                if(i %125==0)
                {
                    k++;
                }
			}
		}		
	}
	printf("%d\n", k);

}