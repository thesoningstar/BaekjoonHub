#include <stdio.h>
 #include <stdlib.h>

	 int Compare(const void *e1, const void *e2);
void PrintArray(const int* arr, int size);

 int Compare(const void *e1, const void *e2) {
		int *p1 = (int*)e1;
	 	int *p2 = (int*)e2;
		return (*p1 - *p2); // 오름차순 정렬
		//return -(*p1 - *p2); // 내림차순 정렬
	 }
 void PrintArray(const int* arr, int size)
{
	 	int i;
	
		for (i = 0; i < size; i++)
		{
			printf("%d\n", arr[i]);
		}
 }





int main()
{
	int a;
	scanf("%d",&a);
	int x[1000000];
	for (int i = 0; i < a; i++)
	{
		scanf("%d", &x[i]);
	}
	
	
	

	qsort(x, a, sizeof(int), Compare);

	
	PrintArray(x, a);
	return 0;
}