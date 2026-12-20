#include<stdio.h>
#include<stack>
#include<string.h>
#include<iostream>

using namespace std;
int n;
int big[200][2];
int Rank[200];
void sol()
{
    for(int i = 0 ; i < n ; i++)
    {
        for(int j = 0 ; j < n ; j ++)
        {
            if(big[i][0] < big[j][0] && big[i][1] <big[j][1])
            {
                Rank[i]++;
            }
     
    }
        cout << Rank[i]+1 <<"\n";
}
}


int main(void)
{
    cin >> n;
    for(int i = 0 ; i <  n ; i++)
    {
        cin >> big[i][0] >> big[i][1];
    }
    
    sol();
    
}
