CC=i686-w64-mingw32-gcc
CC_64=x86_64-w64-mingw32-gcc
CFLAGS=-fno-jump-tables -fno-omit-frame-pointer -shared -Wall -Wno-pointer-arith

# x86 Specs
CPL_86_BASE=cpl link spec/loader.spec bin/capability.x86.o out/out.x86
CPL_86_PIC=cpl link spec/loader_pic.spec bin/capability.x86.o out/out_pic.x86
CPL_86_PIC_MIXIN=cpl link spec/loader_pic_with_mixin.spec bin/capability.x86.o out/out_pic_mixin.x86
CPL_86_COFF_MIXIN=cpl link spec/loader_coff_with_mixin.spec bin/capability.x86.o out/out_coff_mixin.x86

# x64 Specs
CPL_64_BASE=cpl link spec/loader.spec bin/capability.x64.o out/out.x64
CPL_64_PIC=cpl link spec/loader_pic.spec bin/capability.x64.o out/out_pic.x64
CPL_64_PIC_MIXIN=cpl link spec/loader_pic_with_mixin.spec bin/capability.x64.o out/out_pic_mixin.x64
CPL_64_COFF_MIXIN=cpl link spec/loader_coff_with_mixin.spec bin/capability.x64.o out/out_coff_mixin.x64

.PHONY: all x86 x64 out link.x86 link.x64 clean

all: x86 x64 link.x86 link.x64

bin:
	mkdir -p bin

x86: bin
	$(CC) -DWIN_X86 -O1 $(CFLAGS) -c src/services.c -o bin/services.x86.o
	$(CC) -DWIN_X86 -O1 $(CFLAGS) -c src/apihash.c -o bin/apihash.x86.o
	$(CC) -DWIN_X86 -O1 $(CFLAGS) -c src/capability.c -o bin/capability.x86.o
	$(CC) -DWIN_X86 -O0 $(CFLAGS) -c src/mixin.c -o bin/mixin.x86.o

x64: bin
	$(CC_64) -DWIN_X64 -O1 $(CFLAGS) -c src/services.c -o bin/services.x64.o
	$(CC_64) -DWIN_X64 -O1 $(CFLAGS) -c src/apihash.c -o bin/apihash.x64.o
	$(CC_64) -DWIN_X64 -O1 $(CFLAGS) -c src/capability.c -o bin/capability.x64.o
	$(CC_64) -DWIN_X64 -O0 $(CFLAGS) -c src/mixin.c -o bin/mixin.x64.o

out:
	mkdir -p out

link.x86: out
	# x86 Loader PIC Targets
	$(CPL_86_PIC).rotr13.bin %apihash="rotr13"
	$(CPL_86_PIC).djb2.bin %apihash="djb2"
	$(CPL_86_PIC).fnv1a.bin %apihash="fnv1a"
	$(CPL_86_PIC).sdbm.bin %apihash="sdbm"

	# Fails: x86 Loader PIC with Mixin Targets
	# $(CPL_86_PIC_MIXIN).rotr13.bin %apihash="rotr13"
	# $(CPL_86_PIC_MIXIN).djb2.bin %apihash="djb2"
	# $(CPL_86_PIC_MIXIN).fnv1a.bin %apihash="fnv1a"
	# $(CPL_86_PIC_MIXIN).sdbm.bin %apihash="sdbm"

	# x86 Loader COFF with Mixin Targets
	$(CPL_86_COFF_MIXIN).rotr13.o %apihash="rotr13"
	$(CPL_86_COFF_MIXIN).djb2.o %apihash="djb2"
	$(CPL_86_COFF_MIXIN).fnv1a.o %apihash="fnv1a"
	$(CPL_86_COFF_MIXIN).sdbm.o %apihash="sdbm"

link.x64: out
	# x64 Loader PIC Targets
	$(CPL_64_PIC).rotr13.bin %apihash="rotr13"
	$(CPL_64_PIC).djb2.bin %apihash="djb2"
	$(CPL_64_PIC).fnv1a.bin %apihash="fnv1a"
	$(CPL_64_PIC).sdbm.bin %apihash="sdbm"

	# x64 Loader PIC with Mixin Targets
	$(CPL_64_PIC_MIXIN).rotr13.bin %apihash="rotr13"
	$(CPL_64_PIC_MIXIN).djb2.bin %apihash="djb2"
	$(CPL_64_PIC_MIXIN).fnv1a.bin %apihash="fnv1a"
	$(CPL_64_PIC_MIXIN).sdbm.bin %apihash="sdbm"

	# x64 Loader COFF with Mixin Targets
	$(CPL_64_COFF_MIXIN).rotr13.o %apihash="rotr13"
	$(CPL_64_COFF_MIXIN).djb2.o %apihash="djb2"
	$(CPL_64_COFF_MIXIN).fnv1a.o %apihash="fnv1a"
	$(CPL_64_COFF_MIXIN).sdbm.o %apihash="sdbm"

clean:
	rm -rf bin out
