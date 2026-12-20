//
//  main.cpp
//  2188_축사배정
//
//  Created by 손현준 on 2022/10/21.
//

#include <iostream>
#include <vector>

using namespace std;
const int MAX = 1005;
bool c[MAX];
vector<int>v[MAX];
int d[MAX];
int n,m, cnt;


bool DFS(int x){
    for(auto i : v[x]){
        if(c[i])continue;
        c[i] = true;
        if(d[i]==0 || DFS(d[i])){
            d[i] = x;
            return true;
        }
    }
    return false;
}

void init(){
    cin >> n >> m;
    for(int i = 0 ; i < n ; i++){
        int temp;
        cin >> temp;
        while(temp--){
            int k;
            cin >> k ;
            v[i+1].push_back(k);
        }
    }
}

int main(int argc, const char * argv[]) {
    init();
    for(int i = 0 ; i < n ; i++ ){
        fill(c,c+MAX,false);
        if(DFS(i+1))cnt++;
    }
    cout << cnt;
    return 0;
}
