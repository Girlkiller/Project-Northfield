/*
 * Day 002 教学示例：观察类型大小（sizeof）与十六进制输出。
 * 仅用于 LAB 002 观察；不是学习者独立完成的代码。
 * 编译：clang -std=c17 -Wall -Wextra -Wpedantic inspect_sizes.c -o inspect_sizes
 */
#include <limits.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    printf("CHAR_BIT = %d bit(s) per byte (this implementation)\n", CHAR_BIT);

    printf("\n[sizeof: bytes]\n");
    printf("sizeof(char)      = %zu\n", sizeof(char));
    printf("sizeof(short)     = %zu\n", sizeof(short));
    printf("sizeof(int)       = %zu\n", sizeof(int));
    printf("sizeof(long)      = %zu\n", sizeof(long));
    printf("sizeof(long long) = %zu\n", sizeof(long long));
    printf("sizeof(void *)    = %zu\n", sizeof(void *));
    printf("sizeof(size_t)    = %zu\n", sizeof(size_t));

    printf("\n[fixed-width unsigned types]\n");
    printf("sizeof(uint8_t)   = %zu\n", sizeof(uint8_t));
    printf("sizeof(uint16_t)  = %zu\n", sizeof(uint16_t));
    printf("sizeof(uint32_t)  = %zu\n", sizeof(uint32_t));
    printf("sizeof(uint64_t)  = %zu\n", sizeof(uint64_t));

    uint8_t  a = 0x41u;
    uint8_t  b = 0xFFu;
    uint16_t c = 0x1234u;
    uint32_t d = 0xDEADBEEFu;
    uint64_t e = UINT64_C(0x0123456789ABCDEF);

    printf("\n[decimal / hex / fixed-width display]\n");
    printf("uint8_t  0x%02X  decimal=%3u  char='%c'\n", (unsigned)a, (unsigned)a, (char)a);
    printf("uint8_t  0x%02X  decimal=%3u\n", (unsigned)b, (unsigned)b);
    printf("uint16_t 0x%04X  decimal=%u\n", (unsigned)c, (unsigned)c);
    printf("uint32_t 0x%08X  decimal=%u\n", (unsigned)d, (unsigned)d);
    printf("uint64_t 0x%016llX  decimal=%llu\n",
           (unsigned long long)e, (unsigned long long)e);

    printf("\n[width and leading zeros]\n");
    uint16_t small = 0x00AFu;
    printf("uint16_t without width         = 0x%X\n", (unsigned)small);
    printf("uint16_t with %%04X width      = 0x%04X\n", (unsigned)small);
    printf("uint32_t value in %%08X width  = 0x%08X\n", (unsigned)small);
    return 0;
}
