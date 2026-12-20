#include <bits/stdc++.h>
using namespace std;


stack<char>st;
int main() {
    while(1){
        string s;
        while(st.size())st.pop();
        getline(cin,s);
        if(s == ".")break;
        for(auto i : s){
            if(i=='(')st.push('(');
            if(i=='[')st.push('[');
            if(i==')'){
                if(st.size()==0){
                     cout << "no\n";
                    break;
                }
                if(st.top() == '(')st.pop();
                else{
                    cout << "no\n";
                    break;
                }
            }
            if(i == ']'){
                if(st.size()==0){
                     cout << "no\n";
                    break;
                }
                if(st.top() == '[')st.pop();
                else{
                    cout << "no\n";
                    break;
                }
            }
            if(i=='.'&&st.size()==0)cout<<"yes\n";
            if(i=='.'&&st.size()!=0)cout<<"no\n";
        }
    }
} 