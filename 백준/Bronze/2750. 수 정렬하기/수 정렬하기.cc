#include <stdio.h>
#include <stdlib.h>

void sol2750(){
    int n;
    scanf("%d",&n);
    
    int *arr;
    arr = (int*)malloc(sizeof(int)*n);
    
    for(int i = 0 ; i < n ; i++){
        scanf("%d", &arr[i]);
        
    }

    for(int i = 0; i < n-1 ; i++){
        for(int j = 0; j < n-1; j++){
            if(arr[j] > arr[j+1]){
                int temp = arr[j];
                arr[j] = arr[j+1];
                arr[j+1] = temp;
            }
        }
    }
    for(int i = 0 ; i < n; i++){
        printf("%d\n",arr[i]);
    }
    
}
int main() {
    sol2750();
}
