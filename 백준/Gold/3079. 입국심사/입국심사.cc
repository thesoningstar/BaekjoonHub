#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;
long long n, m, low, high, mid, sum, ans;
int arr[100005];
int main() {
    ios_base::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        cin >> arr[i];
    }
    high = 1e18;
    low = 1;
    while (high >= low) {
        mid = (high  + low) / 2;
        long long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += mid / arr[i];
            if (sum >= m) break;
        }
        if (sum >= m) {
            ans = mid;
            high = mid - 1;
        }
        else {
            low = mid + 1;
        } 
    }
    cout << ans << "\n";
}
