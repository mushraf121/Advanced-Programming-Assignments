// pthread_counter.c
// Demonstrates race condition without mutex and correct result with mutex

#include <stdio.h>
#include <pthread.h>

#define NUM_THREADS 4
#define INCREMENTS 1000000

long counter = 0;
pthread_mutex_t lock;

// Thread function WITHOUT synchronization
void* increment_without_mutex(void* arg)
{
for (long i = 0; i < INCREMENTS; i++)
{
counter++; // Race condition occurs here
}
return NULL;
}

// Thread function WITH mutex synchronization
void* increment_with_mutex(void* arg)

{
for (long i = 0; i < INCREMENTS; i++)
{
pthread_mutex_lock(&lock);
counter++;
pthread_mutex_unlock(&lock);
}
return NULL;
}

// Run a test with the given thread function
void run_test(void* (*func)(void*), const char* title)
{
pthread_t threads[NUM_THREADS];

counter = 0;

printf("\n%s\n", title);

// Create threads
for (int i = 0; i < NUM_THREADS; i++)
{
pthread_create(&threads[i], NULL, func, NULL);
}

// Wait for all threads to finish
for (int i = 0; i < NUM_THREADS; i++)
{
pthread_join(threads[i], NULL);

}

printf("Expected counter value: %lld\n",
(long long)NUM_THREADS * INCREMENTS);
printf("Actual counter value: %lld\n", counter);
}

int main()
{
// 1. Without synchronization
run_test(increment_without_mutex,
"----- WITHOUT MUTEX (Race Condition) -----");

// Initialize mutex
pthread_mutex_init(&lock, NULL);

// 2. With mutex synchronization
run_test(increment_with_mutex,
"----- WITH MUTEX (Correct Output) -----");

// Destroy mutex
pthread_mutex_destroy(&lock);

return 0;
}