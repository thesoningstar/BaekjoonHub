#include <iostream>
#include <vector>
using namespace std;
vector<int>seq;
void Make_seq(){
    for(int i = 1 ; i < 47 ; i++){
        for(int j = 1 ; j <= i ; j++){
            seq.push_back(i);
        }
    }
}
int main() {
    int a,b;
    cin >> a >> b;
    Make_seq();
    int sum = 0;
    for(int i = a-1 ; i < b ; i++){
        sum += seq[i];
    }
    cout << sum;
} 