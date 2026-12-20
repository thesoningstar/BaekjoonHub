#include<iostream>
#include<algorithm>
using namespace std;

struct ST{
  int k;
  int e;
  int m;
  string name;
}stu[100005];

int n ;

bool cmp(const ST &a,const ST &b)
{
    if((a.e ==b.e) && (a.k == b.k) && (a.m == b.m))
    {
        return a.name < b.name ? 1 : 0;
    }
    else if((a.k == b.k) &&( a.e == b.e) )
    {
        return a.m > b.m ? 1:0;
    }
    else if(a.k == b.k)
    {
        return a.e < b.e ? 1:0;
    }
    else{
        return a.k > b.k ? 1:0;
    }
} 

int main(void)
{  
    cin >>n;
    for(int i = 0 ; i < n ; i++)
        cin >>stu[i].name>> stu[i].k >> stu[i].e >>stu[i].m ;
    
    sort(stu,stu+n,cmp);

    for(int i = 0 ; i < n ; i++)
        cout << stu[i].name <<"\n";
}