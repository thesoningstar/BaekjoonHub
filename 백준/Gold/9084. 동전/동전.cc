//
//  main.cpp
//  2293_동전1
//
//  Created by 손현준 on 2022/08/11.
//

#include <iostream>
#include<vector>
#include<cstring>
using namespace std;

const int MAX = 10002;
vector<int>coin;
int dp[MAX];
int n,k;
int t ;
int sol(){
    dp[0] = 1;
    for(auto i : coin){
        for(int j = i ; j<=k ; j++){
            dp[j] += dp[j-i];
        }
    }
    return dp[k];
}

void input(){
    memset(dp,0,sizeof(dp));
    coin.resize(0);
    cin >> n;
    for(int i = 0 ; i < n; i++){
        int temp;
        cin >> temp;
        coin.push_back(temp);
    }
    cin >> k;
    cout<< sol()<<"\n";
}

int main(int argc, const char * argv[]) {
    cin >> t;
    while(t--){
        input();
    }
    return 0;
}
