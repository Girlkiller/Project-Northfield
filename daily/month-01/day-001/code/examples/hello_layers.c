/*
 * Day 001 teaching example — not the learner's independent solution.
 * Purpose: observe source -> assembly -> object file -> executable -> process.
 */
#include <stdio.h>

int square(int x) {
    return x * x;
}

int main(void) {
    int n = 7;
    printf("%d^2 = %d\n", n, square(n));
    return 0;
}
