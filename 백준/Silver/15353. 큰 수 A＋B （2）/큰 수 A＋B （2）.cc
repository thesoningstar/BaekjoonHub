#include <iostream>
#include <string>
#include <algorithm>
using namespace std;
int temp;
string A;
string B;
string Stack;
void Swap(){
    if(A.size()<B.size())swap(A,B);
    int temp = A.size() - B.size();
    for(int i = 0 ; i < temp; i++){
        B = "0"+B;
    }
//    cout << B <<"\n";
}

void sol(){
    cin >> A >> B;
    Swap( );
    for(int i = 0 ; i < B.size();i++){
        int x = A[A.size()-1-i]+B[B.size()-1-i]-'0'*2 + temp;
        Stack = to_string(x%10)+Stack;
        temp = x/10;
        
    }
    if(temp == 1){
        Stack = "1"+ Stack;
    }
 
    cout << Stack;

}
int main(int argc, const char * argv[]) {
    sol();
}
