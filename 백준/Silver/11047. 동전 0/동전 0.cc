#include<stdio.h>
int dollar[100];
int num;
int money;
int coin;

void sol(){
    while(money)
    {
        if(money / dollar[num-1] > 0)
        {
            coin += money/dollar[num-1];
            money -= money/dollar[num-1] * dollar[num-1];
         }
        num--;
    }
    printf("%d",coin);
}
int main(void)
{
    scanf("%d %d",&num,&money);
    for(int i = 0 ; i < num ; i++)
    {
        scanf("%d",&dollar[i]);
    }
    sol();
    
}
