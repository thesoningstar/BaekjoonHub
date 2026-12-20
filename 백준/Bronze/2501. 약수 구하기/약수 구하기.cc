#include <stdio.h>

int main(void) {
	int n;
	int k;
	scanf("%d %d", &n, &k);
	int count = 1;
	int arr[10000];

	for (int i = 1; i <= n; i++) {
		if (n % i == 0) {
			arr[count] = i;
			count++;
		}
	}
	printf("%d", arr[k]);
	return 0;
}