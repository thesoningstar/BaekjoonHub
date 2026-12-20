//
//  main.cpp
//  14387_4블록
//
//  Created by 손현준 on 2022/08/06.
//

#include <iostream>
#include <cstring>
#include<algorithm>
#include<vector>
#include<string>
using namespace std;
const int inf = 100000000;
int dp[10*25][1<<10];
string a[25];
int n , m;

int go(int index , int state){
    if(index == n*m){
        if(state == 0) return 0;
        else return -inf;
    }
    if(index > n*m)return -inf;
    int &ans = dp[index][state];
    if(ans != -1) return ans;
    
    int i = index/m;
    int j = index%m;
    
    if(a[i][j] == '1'){
        ans = go(index+1 , state >> 1) +1;
        return ans;
    }
    ans = go(index+1 , state >> 1);
    if((state &1) == 0){
        ans = max(ans, go(index+1 , state >> 1)+1);
    }
    if(i != n-1 && j!= m-1 && (state &1) == 0 && (state &2) == 0){
        if(a[i][j+1] == '.' && a[i+1][j] =='.' && a[i+1][j+1] == '.'){
            ans = max(ans, go(index+2,(state >> 2)| (1<<(m-1))|(1<<(m-2))) + 16);
        }
    }
    return ans;
}

int main(int argc, const char * argv[]) {
    cin >> n >> m;
    vector<string>b(n);
    for(int i = 0 ; i < n ; i++){
        cin >> b[i];
    }
    for(int j = 0 ; j< m ; j++){
        for(int i = 0 ; i < n ; i++){
            a[j] += b[i][j];
        }
    }
    swap(n,m);
    memset(dp,-1,sizeof(dp));
    cout << go(0,0) <<"\n";
}
