//
//  main.cpp
//  1305_광고
//
//  Created by 손현준 on 2022/11/22.
//

#include <iostream>
#include<vector>
using namespace std;

int Make_Table(string pattern){
    int patternSize = pattern.size();
    vector<int>pi(patternSize,0);
    int j = 0;
    int result = 0;
    for(int i = 1 ; i <patternSize ; i++){
        while( j > 0 && pattern[i] != pattern[j]){
            j = pi[j-1];
        }
        if(pattern[i] == pattern[j]){
            pi[i] = ++j;
            result = max(result,j);
            
        }
    }
    return pi[patternSize-1];
}
int main(int argc, const char * argv[]) {
    // insert code here...
    int n = 0 ;
    string t = "";
    cin >> n;
    cin >> t;
    cout << n - Make_Table(t);
    return 0;
}
