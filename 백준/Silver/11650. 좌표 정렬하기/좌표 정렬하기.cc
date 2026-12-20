#include<iostream>
#include<algorithm>
using namespace std;

struct ST{
    int x;
    int y;
}st[100000];

int n;

bool cmp(const ST &a,const ST &b)
{
   if(a.x < b.x)
   {
       return 1;
   }
   else if (a.x > b.x)
   {
       return 0;
   }
   else{
       return a.y < b.y ? 1:0;
   }
    
}
int main(void)
{  
    cin >>n;
    for(int i = 0 ; i < n ; i++)
    {
        cin >> st[i].x >> st[i].y ;
    }
    sort(st,st+n,cmp);
    for(int i = 0 ; i< n ; i++)
        cout << st[i].x <<" "<<st[i].y<<"\n";
}