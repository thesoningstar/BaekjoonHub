#include<stdio.h>

int main()
{

	int h, m;
	int cook;
	int kk = 0;
	scanf("%d %d\n%d", &h, &m,&cook);
	kk = h * 60 + m + cook;
	if (kk >= 1440)
	{
		kk=kk - 1440;
		h = kk / 60;
		m = kk % 60;
	}
	else
	{
		h = kk / 60;
		m = kk % 60;
	}

	printf("%d %d\n", h, m);
}