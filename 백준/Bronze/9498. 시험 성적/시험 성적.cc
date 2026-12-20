#include <stdio.h>

int num;

int main(void) {
  scanf("%d",&num);
  if(num> 89)
  {
    printf("A");
  }
  else if(num > 79)
  {
    printf("B");
  }
  else if(num> 69)
  {
    printf("C");
  }
  else if(num > 59)
  {
    printf("D");
  }
  else{
    printf("F");
  }
  return 0;
}