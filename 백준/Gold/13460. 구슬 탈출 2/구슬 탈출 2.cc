#include <stdio.h>
#include <iostream>
#include <algorithm>
#include <queue>
using namespace std;
string arr[15];
typedef struct{
    int R[2];
    int B[2];
    int check;
}st;
int check[15][15];
int n,m;
int RpointX,RpointY;
int BpointX,BpointY;
int exitX,exitY;
int Rf;
int Bf;
int Nf;
int x[4] = {0,0,1,-1};
int y[4] = {1,-1,0,0};
int cnt;
int cr,cb;
queue<st>q;
void Rmove(int _i)
{
 

    
    while(arr[RpointX+x[_i]][RpointY+y[_i]]!= '#' && !(RpointX+x[_i] == BpointX &&RpointY+y[_i] == BpointY ) )
    {
        cr = 1;
        RpointX += x[_i];
        RpointY += y[_i];
        if(arr[RpointX][RpointY] == 'O')
        {
            Rf = 1;
        }
    }
}
void Bmove(int _i)
{
    if(arr[BpointX+x[_i]][BpointY+y[_i]] == 'O')
    {
        Bf = 1;
        return;
    }
    while(arr[BpointX+x[_i]][BpointY+y[_i]] != '#'&&!(BpointX+x[_i] == RpointX &&BpointY+y[_i] == RpointY ))
    {
        cb = 1;
      
        BpointX += x[_i];
        BpointY += y[_i];
        if(arr[BpointX+x[_i]][BpointY+y[_i]] == 'O')
        {
            Bf = 1;
            return;
            
        }
    }
}
int sol()
{
    q.push({{RpointX,RpointY},{BpointX,BpointY},0});
    while(!q.empty())
    {
        for(int i = 0 ; i < 4 ; i++)
        {
            RpointX = q.front().R[0];
            RpointY = q.front().R[1];
            BpointX = q.front().B[0];
            BpointY = q.front().B[1];
            Nf = q.front().check +1;
            Rf = 0;
            Bf = 0;
            cr = 0;
            cb = 0;
            for(int j = 0 ; j < 2 ; j++)
            {
            Rmove(i);
            Bmove(i);
                if(Bf == 1)
                {
                    continue;
                }

            }
    
            if( Bf == 1 || (cb  == 0 && cr == 0)  || Nf > 10)
            {
                continue;
            }
            if(Rf == 1)
            {
                return Nf;
            }
            q.push({{RpointX,RpointY},{BpointX,BpointY},Nf});

        }
        q.pop();
    }
    return -1;
}
int main(void)
{
    cin >> n >> m;
    for(int i = 0 ; i < n ; i++)
    {
        cin >> arr[i];
    }
    for(int i = 0 ; i < n ; i++)
    {
        for(int j = 0 ; j < m ; j++)
        {
            if(arr[i][j] == 'B')
            {
                BpointX = i;
                BpointY = j;
            }
            if(arr[i][j]== 'R')
            {
                RpointX = i;
                RpointY = j;
            }
            if(arr[i][j] == 'O')
            {
                exitX = i;
                exitY = j;
                
            }
        }
    }
   
    cout << sol();
}


