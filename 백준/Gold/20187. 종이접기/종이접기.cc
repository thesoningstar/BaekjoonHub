#include <iostream>
#include <vector>
#include <stack>
#include <algorithm>
#include <memory.h>

using namespace std;

char a[31];
int ans[2005][2005];

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    int k; cin >> k;
    for(int i=0; i<2*k; i++){ cin >> a[i]; }
    cin >> ans[0][0];
    int x=1, y=1;
    for(int i=2*k-1; i>=0; i--){
        if(a[i]=='L'){
            for(int i=0; i<x; i++){
                for(int j=0; j<y; j++){
                    ans[i][2*y-1-j]=ans[i][j]^1;
                }
            }
            y*=2;
        }
        if(a[i]=='R'){
            for(int i=0; i<x; i++){
                for(int j=0; j<y; j++){
                    ans[i][j+y]=ans[i][j];
                }
            }
            for(int i=0; i<x; i++){
                for(int j=0; j<y; j++){
                    ans[i][j]=ans[i][2*y-1-j]^1;
                }
            }
            y*=2;
        }
        if(a[i]=='D'){
            for(int i=0; i<x; i++){
                for(int j=0; j<y; j++){
                    ans[i+x][j]=ans[i][j];
                }
            }
            for(int i=0; i<x; i++){
                for(int j=0; j<y; j++){
                    ans[i][j]=ans[2*x-1-i][j]^2;
                }
            }
            x*=2;
        }
        if(a[i]=='U'){
            for(int i=0; i<x; i++){
                for(int j=0; j<y; j++){
                    ans[2*x-1-i][j]=ans[i][j]^2;
                }
            }
            x*=2;
        }
    }
    for(int i=0; i<x; i++){
        for(int j=0; j<y; j++){
            cout << ans[i][j] << " ";
        }
        cout << "\n";
    }
    return 0;
}