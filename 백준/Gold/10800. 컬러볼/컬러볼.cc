#include<bits/stdc++.h>

using namespace std;
struct Ball{
    int c;
    int s;
    int idx;
}ball[200002];

int N;
int sum;
int ret[200002];
int color[200002];
int samesize;
int samecolor;
bool COMP(const Ball &a,const Ball &b)
{
    if (a.s==b.s){
        return a.c < b.c;
    }
    return a.s < b.s;
}

int main()
{
    scanf("%d",&N);
    for(int i= 0 ; i <N ; i++){
        scanf("%d %d",&ball[i].c,&ball[i].s);
        ball[i].idx = i;
    }
    sort(ball,ball+N,COMP);

    for(int i = 0 ; i < N ; i++)
    {
        if(i){
            ball[i].s == ball[i-1].s ? samesize+=ball[i].s: samesize =0;
            if(ball[i].s == ball[i-1].s && ball[i].c == ball[i-1].c )
            {
                samecolor += ball[i].s;
            }
            else{
                samecolor = 0;
            }
        }

        sum += ball[i].s;
        color[ball[i].c] +=ball[i].s ; 
        ret[ball[i].idx] = sum - color[ball[i].c] - samesize + samecolor;    
    }
    for(int i = 0 ; i < N ; i++)
        cout << ret[i]<<"\n";

    return 0;
}


