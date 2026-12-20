#include<stdio.h>
#include<stack>
#include<string.h>

int k;
int num;


void sol()
{
    std::stack<int>S;
    for(int i = 0 ;  i < k ; i++)
    {
        scanf("%d",&num);
        if(num)
        {
            S.push(num);
        }
        else{
            S.pop();
        }
    }
    num = 0;
    while(S.empty() != 1)
    {
        num += S.top();
        S.pop();
        
    }
    printf("%d",num);
    
}


int main(void)
{
    scanf("%d",&k);
    
    sol();
    
}
