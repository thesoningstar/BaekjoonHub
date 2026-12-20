//
//  main.cpp
//  2565_전깃줄
//
//  Created by 손현준 on 2022/08/11.
//

#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
const int MAX = 550;
int dp[MAX];
int cross_cnt = 0;
vector<pair<int,int>>electri_code;
int n,ans;

int sol(){
    
    for(int i = 0 ; i < n-1; i++){
        for(int j =  i +1 ; j< n; j++){
            int a = electri_code[i].second;
            int b = electri_code[j].second;
            if(a < b){
                dp[j] = max(dp[j] , dp[i]+1);
                ans = max(ans,dp[j]);
            }
        }
    }
    return n - (ans+1);
}
void input( ){
    cin >> n;
    for(int i = 0 ; i < n ; i++){
        int start,end;
        cin >> start>> end;
        electri_code.push_back({start,end});
    }
    sort(electri_code.begin(),electri_code.end());
}


int main(int argc, const char * argv[]) {
    input();
    cout << sol();
    return 0;
}
