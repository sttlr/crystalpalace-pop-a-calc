#include <windows.h>

WINBASEAPI UINT WINAPI KERNEL32$WinExec( LPCSTR lpCmdLine, UINT uCmdShow );

void go() {
	const char sCalc[] = {
		'c', 'a', 'l', 'c', '\0'  // stack strings for OPSEC
	};

	KERNEL32$WinExec( (LPCSTR)sCalc, SW_NORMAL );
}
