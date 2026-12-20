#include <stdio.h>


int L;
int main(void){
  scanf("%d",&L);
  printf("%d",L/5+ ( L%5 != 0));
}