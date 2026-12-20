#include <stdio.h>
int h,m;

int main(void) {

  scanf("%d %d",&h,&m);
  
  m += h*60 ;
  m-= 45;
  if(m < 0)m += 60*24;

  printf("%d %d",(m/60)%24,m%60);
  return 0;
}