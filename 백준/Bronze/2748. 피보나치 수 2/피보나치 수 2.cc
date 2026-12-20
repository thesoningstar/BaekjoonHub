#include<stdio.h>

long long int num;
long long int check[10000000];

long long int sol(long long int a)
{
   if(a == 0)
   {
       return 0;
   }
    if(a<=2)
    {
        return 1;
    }
    if(check[a])
        return check[a];
   
    return check[a] = sol(a-1) + sol(a-2);
 }

int main(void)
{
    scanf("%lld",&num);
    
    printf("%lld",sol(num));
    
}

