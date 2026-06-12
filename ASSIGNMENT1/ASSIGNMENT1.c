#include <stdio.h>
#include <time.h>
int main() {
int n;
clock_t start, end;
double time_taken;
printf("Enter value of n: ");
scanf("%d", &n);
start = clock();
int a = 10 + 20; // constant operation
end = clock();
time_taken = ((double)(end - start)) / CLOCKS_PER_SEC;
printf("O(1) Time taken: %f seconds\n", time_taken);
start = clock();
int sum = 0;
for(int i = 0; i < n; i++) {
sum += i;
}
end = clock();
time_taken = ((double)(end - start)) / CLOCKS_PER_SEC;

printf("O(n) Time taken: %f seconds\n", time_taken);
start = clock();
int count = 0;
for(int i = 0; i < n; i++) {
for(int j = 0; j < n; j++) {
count++;
}
}
end = clock();
time_taken = ((double)(end - start)) / CLOCKS_PER_SEC;
printf("O(n^2) Time taken: %f seconds\n", time_taken);

return 0;
}