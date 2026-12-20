#include<stdio.h>
int num;
int cnt;
int temp;
int cur;
void sol()
{
    int i ;
    i = 665;
    while(num != cnt)
    {
        cur = i;
        while(99<cur)
        {
            if(cur % 1000 ==666)
            {
                cnt++;
                temp=i;
                break;
            }
            cur /=10;
        }
        i++;
    }
    printf("%d",temp);
    
}
int main(void)
{
    
    scanf("%d",&num);
    
    sol();
    
}
