#include <stdio.h>
#include <math.h>

int d,wr,hr;

int main(void){
  scanf("%d %d %d",&d,&wr,&hr);
  
  double temp = sqrt(wr*wr + hr*hr);
  double x = wr * (d /temp);
  double y = hr * (d/temp);

  printf("%d %d",(int)x,(int)y);
}