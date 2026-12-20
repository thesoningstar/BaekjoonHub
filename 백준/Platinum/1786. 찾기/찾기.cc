//
//  main.cpp
//  KMP
//
//  Created by 손현준 on 2022/11/22.
//

#include <iostream>
#include <vector>

using namespace std;
int cnt = 0;
vector<int> location;
vector<int> MakeTable(string pattern){
    int pattenSize = pattern.size();
    
    vector<int>table(pattenSize, 0);
    int j = 0;
    for(int i = 1 ; i < pattenSize; i++){
        while(j > 0 && pattern[i] != pattern[j]){
            j = table[j-1];
        }
        if(pattern[i] == pattern[j]){
            table[i] = ++j;
        }
    }
    return table;
    
}

void KMP(string parent , string pattern){
    vector<int> table = MakeTable(pattern);
    int patternSize = pattern.size();
    int parentSize = parent.size();
    int j = 0;
    
    for(int i = 0 ; i < parentSize; i++){
        while(j > 0 && parent[i]!= pattern[j]){
            j = table[j-1];
        }
        if(parent[i] == pattern[j]){
            if(j == patternSize - 1){

                location.push_back(i-patternSize+2);
                cnt++;
                j = table[j];
            }
            else{
                j++;
            }
        }
        
    }
}



int main(int argc, const char * argv[]) {
    // insert code here...
    string parent = "";
    string pattern = "";
    getline(cin,parent);
    getline(cin , pattern);
    KMP(parent, pattern);
    cout << cnt <<"\n";
    for(auto i : location){
        cout << i <<" ";
    }
    return 0;
}
