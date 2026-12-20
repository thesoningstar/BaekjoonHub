#include<stdio.h>

int main(void)
{
	int A, B, V;
	scanf("%d %d %d", &A, &B, &V);

	int V_cur = (V - A) / (A - B);
	if (V_cur * (A - B) >= V - A)
	{
		printf("%d\n", V_cur + 1);
	}
	else
	{
		printf("%d\n", V_cur + 2);
	}


}