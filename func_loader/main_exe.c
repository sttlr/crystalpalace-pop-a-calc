#include <windows.h>
#include <stdio.h>

__attribute__((section(".text")))
unsigned char shellcode[] = "...";

int entry() {
    typedef void (*func_t)(void);
    func_t func = (func_t)shellcode;
    func();

    return 0;
}
