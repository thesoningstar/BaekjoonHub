#include<stdio.h>

#define MAX 100005

int tree[MAX*4];
int size;

int init(int node, int start, int end){
    if (start == end )return tree[node] = 1;
    int mid = (start + end ) / 2;
    return tree[node] = init(node*2, start, mid) + init(node*2+1, mid+1, end);
}
// idx 번 사람을 제거: 그 구간을 포함하는 모든 값 -1
void update(int node, int start, int end, int idx){
    if(idx < start || idx > end) return;
    if (start == end){
        tree[node] = 0;
        return ;
    }
    int mid = (start + end)/2;
    update(node*2, start, mid, idx);
    update(node*2+1, mid+1, end, idx);
    tree[node] = tree[node*2] + tree[node*2+1];
    return;
}
//t번째 생존자 실제 위치
int query(int node, int start, int end, int t){
    if(start == end)return start;
    int mid = (start + end)/2;
    if(tree[node*2] >= t){
        return query(node*2, start, mid, t);
    }
    else{
        return query(node*2+1, mid+1, end, t - tree[node*2]);
    }
}


int main(void){
    int n,k;
    scanf("%d %d",&n, &k); 
    init(1, 1, n);
    int rem = n;
    int cnt = 0;
    printf("<");
    while(rem){
        cnt = (cnt + k - 1) % rem;
        int kill_idx = query(1,1,n,cnt+1);
        printf("%d",kill_idx);
        update(1,1,n,kill_idx);
        if(rem != 1){
            printf(", ");
        }
        rem--;
    }
    printf(">");

}