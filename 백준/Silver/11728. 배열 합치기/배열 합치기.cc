#include<bits/stdc++.h>

using namespace std;
vector<int >a;
vector<int>b;
int n1,n2;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);
    cin >> n1 >> n2;
    for(int i = 0 ; i < n1 ; i++){
        int temp;
        cin >> temp;
        a.push_back(temp);
    }
    for(int i = 0 ; i < n2 ; i++){
        int temp;
        cin >> temp;
        b.push_back(temp);
    }
    int a_p = 0;
    int b_p = 0;

    for(int i = 0 ; i < n1+n2; i ++){
        if(a_p >= n1){
            cout << b[b_p] <<" ";
            b_p++;
            continue;
        } 
        if(b_p >= n2){
            cout << a[a_p] <<" ";
            a_p++;
            continue;
        }
        if(a[a_p] < b[b_p]){
            cout << a[a_p] <<" ";
            a_p++;
        }
        else{
            cout << b[b_p] <<" ";
            b_p++;
        }
    }


} 