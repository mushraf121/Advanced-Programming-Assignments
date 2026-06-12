#include <stdio.h>

void traverse(int arr[], int n) {
printf("Array: ");
for(int i = 0; i < n; i++) {
printf("%d ", arr[i]);
}
printf("\n");
}

void reverse(int arr[], int n) {
int rev[n];
for(int i = 0; i < n; i++) {
rev[i] = arr[n - i - 1];
}

printf("Reversed: ");
for(int i = 0; i < n; i++) {
printf("%d ", rev[i]);
}
printf("\n");
}

int factorial(int n) {
if(n <= 1)
return 1;
return n * factorial(n - 1);
}

int main() {
int arr[] = {1, 2, 3, 4, 5};
int n = sizeof(arr) / sizeof(arr[0]);
int num = 5;

traverse(arr, n);
reverse(arr, n);
printf("Factorial of %d = %d\n", num, factorial(num));

printf("\nSpace Complexity Analysis:\n");
printf("Operation 1 (Traversal) -> O(1)\n");
printf("Operation 2 (Reverse with extra array) -> O(n)\n");
printf("Operation 3 (Recursive factorial) -> O(n)\n");

return 0;