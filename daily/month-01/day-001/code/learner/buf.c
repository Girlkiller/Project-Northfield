#include <stdio.h>
#include <unistd.h>

// setvbuf(stdout, NULL, _IONBF, 0);
int main(void) {
    printf("A\n");
    fflush(stdout);
    sleep(10);
    printf("B\n");
    return 0;
}
