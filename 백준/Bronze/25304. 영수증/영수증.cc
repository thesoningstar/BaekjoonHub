#include <stdio.h>
#include <iostream>
using namespace std;

void sol25304() {
    int x, n;
    cin >> x;
    cin >> n;
    int total = 0;
    for (int i = 0; i < n; i++) {
        int a,b;
        cin >> a >> b;
        total += a*b ;
    }
    if (total == x) {
        cout << "Yes";
    }
    else {
        cout << "No";
    }
}
void sol1008() {
    double a,b;
    cin >> a >> b;
    double k = a/b;
    printf("%.13llf",k);
}

int main() {
    sol25304();
    return 0;
}

