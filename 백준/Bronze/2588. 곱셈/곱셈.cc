#include <stdio.h>

void sol2588() {
    int a,b;
    scanf("%d %d",&a,&b);
    printf("%d\n",a * (b%10));
    printf("%d\n",a * (b/10%10));
    printf("%d\n",a * (b/100%10) );
    printf("%d\n",a * b);
}
int main() {
    sol2588();
}