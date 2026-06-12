#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <unistd.h>

#define BUFFER_SIZE 5
#define TOTAL_ITEMS 10

// Shared buffer and indices
int buffer[BUFFER_SIZE];
int in = 0;
int out = 0;

// Semaphores
sem_t empty; // Number of empty slots
sem_t full; // Number of filled slots
sem_t mutex; // Binary semaphore for mutual exclusion

// Producer thread
void *producer(void *arg)
{
for (int item = 1; item <= TOTAL_ITEMS; item++)
{
// Wait for an empty slot
sem_wait(&empty);

// Lock critical section
sem_wait(&mutex);

// Insert item into buffer
buffer[in] = item;
printf("Producer produced %d at index %d\n", item, in);

// Move to next index (circular buffer)
in = (in + 1) % BUFFER_SIZE;

// Unlock critical section
sem_post(&mutex);

// Signal that one item is available
sem_post(&full);

// Simulate production delay

sleep(1);
}

return NULL;
}

// Consumer thread
void *consumer(void *arg)
{
for (int i = 1; i <= TOTAL_ITEMS; i++)
{
int item;

// Wait until an item is available
sem_wait(&full);

// Lock critical section
sem_wait(&mutex);

// Remove item from buffer
item = buffer[out];
printf("Consumer consumed %d from index %d\n", item, out);

// Move to next index (circular buffer)
out = (out + 1) % BUFFER_SIZE;

// Unlock critical section
sem_post(&mutex);

// Signal that one slot is empty
sem_post(&empty);

// Simulate consumption delay
sleep(2);
}

return NULL;
}

int main()
{
pthread_t producerThread, consumerThread;

// Initialize semaphores
sem_init(&empty, 0, BUFFER_SIZE); // All slots empty initially
sem_init(&full, 0, 0); // No items initially
sem_init(&mutex, 0, 1); // Mutex unlocked

// Create producer and consumer threads
pthread_create(&producerThread, NULL, producer, NULL);
pthread_create(&consumerThread, NULL, consumer, NULL);

// Wait for both threads to finish
pthread_join(producerThread, NULL);
pthread_join(consumerThread, NULL);

// Destroy semaphores
sem_destroy(&empty);

sem_destroy(&full);
sem_destroy(&mutex);

printf("\nAll items produced and consumed successfully.\n");

return 0;
}