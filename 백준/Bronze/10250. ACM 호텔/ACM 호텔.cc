#include<stdio.h>

int h[100];
int w[100];
int n[100];

int main()
{
	int hcnt = 0;
	int wcnt = 1;
	int t;
	scanf("%d", &t);

	for (int i = 1; i <= t; i++)
	{
		scanf("%d %d %d", &h[i], &w[i], &n[i]);
	}

	for (int i = 1; i <= t; i++)
	{
		for (int j = 1; j <= n[i]; j++)
		{
			
			
			if (hcnt >= h[i])
			{
				hcnt = 0;
				wcnt++;
			}
			hcnt++;
		}
		h[i] = hcnt;
		w[i] = wcnt;
		 hcnt = 0;
	     wcnt = 1;

	}
		for (int i = 1; i <= t; i++)
		{
			printf("%d\n",(h[i] * 100) + w[i]);
		}
	


}