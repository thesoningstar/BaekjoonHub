//
//  main.cpp
//  2188_축사배정 or 11375_열혈강호
//
//  Created by 손현준 on 2022/10/21.
//

#include <iostream>
#include <vector>

using namespace std;
const int MAX = 101;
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
    while(m--){
        int a ,b;
        cin >> a >> b;
        v[a].push_back(b);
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

