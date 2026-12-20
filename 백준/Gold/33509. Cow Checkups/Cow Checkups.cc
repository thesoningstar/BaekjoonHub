#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;

    vector<int> a_lst(n), b_lst(n);
    for (int i = 0; i < n; i++) {
        cin >> a_lst[i];
    }
    for (int i = 0; i < n; i++) {
        cin >> b_lst[i];
    }

    vector<int> cnt_lst(n + 1, 0);
    int total_k = 0;

    // Calculate initial total_k
    for (int i = 0; i < n; i++) {
        if (a_lst[i] == b_lst[i]) {
            total_k++;
        }
    }

    // First pass: center at a single index
    for (int start = 0; start < n; start++) {
        int l = start - 1;
        int r = start + 1;
        int total = total_k;
        cnt_lst[total]++;

        while (l >= 0 && r < n) {
            int temp = (a_lst[l] == b_lst[l]) + (a_lst[r] == b_lst[r]);
            int c_temp = (a_lst[r] == b_lst[l]) + (a_lst[l] == b_lst[r]);
            int distance = c_temp - temp;
            total += distance;

            l--;
            r++;
            cnt_lst[total]++;
        }
    }

    // Second pass: center between two indices
    for (int start = 0; start < n; start++) {
        int l = start;
        int r = start + 1;
        int total = total_k;

        while (l >= 0 && r < n) {
            int temp = (a_lst[l] == b_lst[l]) + (a_lst[r] == b_lst[r]);
            int c_temp = (a_lst[r] == b_lst[l]) + (a_lst[l] == b_lst[r]);
            int distance = c_temp - temp;
            total += distance;

            l--;
            r++;
            cnt_lst[total]++;
        }
    }

    // Print the results
    for (int cnt : cnt_lst) {
        cout << cnt << endl;
    }

    return 0;
}