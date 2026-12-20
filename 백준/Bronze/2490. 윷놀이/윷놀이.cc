#include<stdio.h>
int a[4][5];
int cnt[4];
char abc[6] = { 'E','A','B','C','D' };
int main()
{
	
	for (int i = 1; i <= 3; i++)
	{
		scanf("%d %d %d %d", &a[i][1], &a[i][2], &a[i][3], &a[i][4]);
	}
	for (int i = 1; i <= 3; i++)
	{
		for (int j = 1; j <= 4; j++)
		{
			if (a[i][j] == 0)
			{
				cnt[i]++;
			}
			
		}
		printf("%c\n", abc[cnt[i]]);
	}
}