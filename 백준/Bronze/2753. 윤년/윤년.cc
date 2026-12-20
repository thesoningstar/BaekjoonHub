#include <stdio.h>
int a;
int main() {
	scanf("%d", &a);	// double 입력은 %lf 
  printf("%d",(a % 4 == 0 && (a % 100 != 0 || a % 400 == 0)));

}