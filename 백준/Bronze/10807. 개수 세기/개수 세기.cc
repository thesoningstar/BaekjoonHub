#include <stdio.h>
#include <iostream>
using namespace std;

void sol10807() {
    int n ;
    int arr[105];
    cin >> n;
    for (int i = 0 ; i < n ; i++) {
        cin >> arr[i];
    }
    int k ;
    cin >> k;
    int cnt = 0;
    for (int i = 0 ; i < n ; i++) {
        if (arr[i] == k) {
            cnt++;
        }
    }
    cout << cnt << endl;
}

int main() {
    sol10807();
    return 0;
}

