#include<stdio.h>

int A_win[10];
int B_win[10];
int Acnt;
int Bcnt;

int main(void)
{
	for (int i = 0; i < 10 ; i++)
	{
		scanf("%d", &A_win[i]);
	}
	for (int i = 0; i < 10 ; i++)
	{
		scanf("%d", &B_win[i]);
		if (A_win[i] > B_win[i])
		{
			Acnt++;
		}
		else if (A_win[i] < B_win[i])
		{
			Bcnt++;
		}
	}
	
	if (Acnt > Bcnt)
	{
		printf("A\n");
	}
	else if (Bcnt > Acnt)
	{
		printf("B\n");
	}
	else {
		printf("D\n");
	}

}