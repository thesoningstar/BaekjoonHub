#include<stdio.h>
#include<algorithm>
#include<stack>
int make_chu[3000000];
int num;
int chu[14];
int max;
int cnt;
void sol(int idx,int _chu)
{
    if(idx  == num+1)
    {
        return;
    }
    if(_chu >= 0)
    {
        if(make_chu[_chu]  == 0)
        {
            make_chu[_chu] =1;
            cnt++;
        }
    }
    sol(idx +1,_chu +chu[idx] );
    sol(idx +1,_chu - chu[idx] );
    sol(idx +1, _chu );
}
int main(void)
{
    scanf("%d",&num);
    for(int i = 0; i<num ; i++)
    {
        scanf("%d",&chu[i]);
        max += chu[i];
        
    }
    sol(0,0);
    printf("%d",max - cnt+1);
    
}
