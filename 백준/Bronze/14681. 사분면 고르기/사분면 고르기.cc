#include <stdio.h>
int x,y;
int main() {
	scanf("%d %d", &x,&y);	// double 입력은 %lf 
  printf("%d", (x < 0) ?2+(y < 0) :(1+(y < 0)*3));
}