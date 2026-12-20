#include<iostream>
#include<algorithm>
using namespace std;
int n,m,d[300001]={2000000000},i,k;
int main(){
    cin>>n>>m;
    for(i=1;i<=n;i++)cin>>k,d[i]=min(d[i-1],k);
    while(m--){
        scanf("%d",&k);
        while(n>0&&d[n]<k)n--;
        n--;
    }
    cout<<(n>=0?n+1:0);
}