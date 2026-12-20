#include<bits/stdc++.h>
using namespace std;

int A[100006];
int B[100006];
int n,n2;
int sol(int k , int last, int start)
{
    if(last == start+1){
        if(A[last] == k || A[start] == k) return 1;
        else return 0;
    }
    if(k > A[(last+start)/2])return sol(k,last,(last+start)/2);
    else if(k < A[(last+start)/2])return sol(k,(last+start)/2,start);
    else return 1;

    
}
int main(void)
{
    cin >> n;
    for(int i = 0 ; i < n ; i++)scanf("%d" ,&A[i]);
    sort(A,A+n);
    cin >> n2; 
    for(int i = 0 ; i < n2 ; i++ ){
        scanf("%d",&B[i]);
        printf("%d\n",sol(B[i],n-1,0));
    }

}