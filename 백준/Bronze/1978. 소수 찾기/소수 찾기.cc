#include<stdio.h>
int k[100];

int main(void)
{
	int a;
	int cnt =0;
	int cntt = 0;
	scanf("%d",&a);
	for (int i = 1; i <= a; i++)
	{
		scanf("%d", &k[i]);
		
	}
	for (int i = 1; i <= a; i++)
	{
		
		
		for (int j = 1; j < k[i]; j++)
		{
			if (k[i] == 1)
			{
				cnt++;

			}
			
			if (k[i] % j == 0)
			{
				cnt++;
			}
			
		}
		if (cnt == 1||k[i]==2)
		{
			cntt++;
		}
		cnt = 0;
	}
	printf("%d", cntt );
}
