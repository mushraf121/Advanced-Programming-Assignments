#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
char *data;
size_t length; // Number of characters currently stored (excluding '\0')
size_t capacity; // Total allocated size of data buffer
} StringBuffer;

/*
* Initialize a new StringBuffer with the given initial capacity.
* Returns NULL if memory allocation fails.
*/
StringBuffer *sb_init(size_t initial_capacity) {
// Capacity must be at least 1 so we can store the null terminator.
if (initial_capacity < 1) {
initial_capacity = 1;
}

StringBuffer *sb = malloc(sizeof(StringBuffer));
if (sb == NULL) {

fprintf(stderr, "Error: malloc failed for StringBuffer.\n");
return NULL;
}

sb->data = malloc(initial_capacity * sizeof(char));
if (sb->data == NULL) {
fprintf(stderr, "Error: malloc failed for data buffer.\n");
free(sb);
return NULL;
}

sb->length = 0;
sb->capacity = initial_capacity;
sb->data[0] = '\0';

return sb;
}

/*
* Append a C string to the StringBuffer.
* Automatically doubles capacity until the string fits.
* Returns 0 on success, -1 on failure.
*/
int sb_append(StringBuffer *sb, const char *str) {
if (sb == NULL || str == NULL) {
return -1;

}

size_t str_len = strlen(str);
size_t required = sb->length + str_len + 1; // +1 for '\0'

// Grow buffer until it can hold the new string.
if (required > sb->capacity) {
size_t new_capacity = sb->capacity;

while (new_capacity < required) {
new_capacity *= 2;
}

// Safe realloc: store in a temporary pointer first.
char *temp = realloc(sb->data, new_capacity * sizeof(char));
if (temp == NULL) {
fprintf(stderr, "Error: realloc failed.\n");
return -1;
}

sb->data = temp;
sb->capacity = new_capacity;

printf("Buffer grew to capacity: %zu\n", sb->capacity);
}

// Copy new string to the end of existing data.
memcpy(sb->data + sb->length, str, str_len + 1); // includes '\0'
sb->length += str_len;

return 0;
}

/*
* Free all memory associated with the StringBuffer.
*/
void sb_free(StringBuffer *sb) {
if (sb != NULL) {
free(sb->data);
free(sb);
}
}

int main(void) {
// Start with a very small capacity to force multiple growth operations.
StringBuffer *sb = sb_init(4);
if (sb == NULL) {
return 1;
}

printf("Initial capacity: %zu\n", sb->capacity);

// These appends will cause the buffer to grow several times:
// 4 -> 8 -> 16 -> 32
if (sb_append(sb, "Hi") != 0 ||
sb_append(sb, ", ") != 0 ||
sb_append(sb, "this is a dynamic string buffer example.") != 0) {
sb_free(sb);
return 1;
}

printf("Final string: %s\n", sb->data);
printf("Length: %zu\n", sb->length);
printf("Final capacity: %zu\n", sb->capacity);

// Destructor: prevents memory leaks.
sb_free(sb);

return 0;
}