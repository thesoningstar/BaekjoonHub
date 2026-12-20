//
//  main.cpp
//  5639_이진검색트리
//
//  Created by 손현준 on 2022/06/15.
//

#include <iostream>
#include <stack>
#include <vector>


using namespace std;

vector<int>tree;

void postorder(int start , int end){
    if(start >= end){
        return;
    }
    if(start +1 == end ){
        cout << tree[start] <<"\n";
        return;
    }
    int root = tree[start];
    int right = end;

    for(int i = start+1 ; i < end;i++){
        if(root < tree[i]){
            right = i;
            break;
        }
    }
    postorder(start+1, right);
    postorder(right, end);
    
    cout << root << "\n";
}
int main(int argc, const char * argv[]) {
    int temp;
    int cnt = 0;
    while(cin >> temp){

        tree.push_back(temp);
        cnt++;
    }
    postorder(0,cnt);
}
