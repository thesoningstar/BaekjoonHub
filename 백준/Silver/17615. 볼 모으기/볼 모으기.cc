#include<bits/stdc++.h>

using namespace std;

string ball;
int red,blue,cnt[2],n;
int sol;
int main() {
    cin >> n;
    cin >> ball;
    cnt[0] =1;
    cnt[1] = 1;
    for(int i = 0 ; i < n; i++)
    {
        if(ball[i] == 'R')red++;
    }
    blue = n - red;
    for(int i  = 0 ; i < n -1 ;i++){
        if(ball[i] == ball[i+1])
            cnt[0]++;
        else 
            break;
    }
    for(int i = n-1 ;  i > 0; i--)
    {
        if(ball[i] == ball[i-1])
        {
            cnt[1]++;
        }
        else break;
    }  

    if(ball[0] == 'B')
    {
        sol = blue - cnt[0];
    }
    else{
        sol = red - cnt[0];
    }

    if(ball[n-1] == 'B'){
        sol = min(sol,blue - cnt[1]);
    }
    else{
        sol = min(sol ,red - cnt[1]);
    }
    sol = min(blue,sol);
    sol = min(red ,sol);

    cout <<sol;
}