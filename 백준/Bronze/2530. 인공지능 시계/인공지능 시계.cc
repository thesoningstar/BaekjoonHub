#include<stdio.h>



int main()
{
	int hcnt = 0;
	int mcnt = 0;
	int scnt = 0;
	int h, m, s;
	int ss;
	int k;
	scanf("%d %d %d", &h, &m, &s);
	scanf("%d",&ss);
	k = (h * 3600) +( m * 60) +( s + ss);
	
	while (1)
	{
		if (k >= 86400)
		{
			k = k - 86400;
		}
		if (k < 86400)
		{
			if (k >= 3600)
			{
				k = k - 3600;
				hcnt++;
			}
			else if (k<3600 &&k >= 60)
			{
				k = k - 60;
				mcnt++;
			}
			else if (k < 60)
			{
				scnt = k;
				break;
			}

		}
	}

	printf("%d %d %d", hcnt, mcnt, scnt);

}