#include <bits/stdc++.h>
using namespace std;

int n,k;

string num;

void sol(){
    stack<char>S;
    for(int i = 0; i < num.size();i++){
        char s = num[i];
        while(!S.empty() && k != 0){
           if(S.top() >= s)break;
           else {     
               S.pop();
               k--;
           }
         }
        S.push(num[i]);
    }
    while(k--)S.pop();
    stack<char>temp;
    while(!S.empty()){
        temp.push(S.top());
        S.pop();
    }
    while(!temp.empty()){
        cout << temp.top();
        temp.pop();
    }
}
int main() {
    cin >> n >> k;
    cin >> num;
    sol();

}