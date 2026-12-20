#include <iostream>
#include <algorithm>

using namespace std;
string Pythagoras_sol(int a, int b, int c){
    return (a*a + b*b == c*c) ? "right\n" : "wrong\n";
}
int arr[3];
int main() {
    while(1){
        cin >> arr[0] >> arr[1] >> arr[2];
        sort(arr,arr+3);
        if(arr[0]+ arr[1] + arr[2] == 0)break;  
        cout<< Pythagoras_sol(arr[0],arr[1],arr[2]);
    }
} 