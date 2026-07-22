#
# Bring alternate API hashing into LibTCG's findModuleByHash and findFunctionByHash resolvers
#
 
rotr13.x86:
    dfr "_resolve" "ror13" "KERNEL32, NTDLL"
	dfr "_resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "_findFunctionByHash"

sdbm.x86:
    # load our implementation of our hash algo implementations onto the stack
    load "../bin/apihash.x86.o"
        # merge 
        merge
 
    # opt into Dynamic Function resolution and pass SDBM hashes to our _resolve function
    dfr "_resolve" "sdbm" "KERNEL32, NTDLL"
 
    # redirect the ror13 local functions (in LibTCG) to our SDBM implementations
    redirect "_hash_function" "_sdbm_function"
    redirect "_hash_module"   "_sdbm_module"

	# Use strings resolver for everything else
	dfr "_resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "_findFunctionByHash"
 
djb2.x86:
    load "../bin/apihash.x86.o"
        merge
 
    dfr "_resolve" "djb2" "KERNEL32, NTDLL"
 
    redirect "_hash_function" "_djb2_function"
    redirect "_hash_module"   "_djb2_module"

	dfr "_resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "_findFunctionByHash"
 
fnv1a.x86:
    load "../bin/apihash.x86.o"
        merge
 
    dfr "_resolve" "fnv1a" "KERNEL32, NTDLL"
 
    redirect "_hash_function" "_fnv1a_function"
    redirect "_hash_module"   "_fnv1a_module"

	dfr "_resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "_findFunctionByHash"

rotr13.x64:
    dfr "resolve" "ror13" "KERNEL32, NTDLL"
	dfr "resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "findFunctionByHash"
	
sdbm.x64:
    load "../bin/apihash.x64.o"
        merge
 
    dfr "resolve" "sdbm" "KERNEL32, NTDLL"
 
    redirect "hash_function" "sdbm_function"
    redirect "hash_module"   "sdbm_module"
	
	dfr "resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "findFunctionByHash"

djb2.x64:
    load "../bin/apihash.x64.o"
        merge
 
    dfr "resolve" "djb2" "KERNEL32, NTDLL"
 
    redirect "hash_function" "djb2_function"
    redirect "hash_module"   "djb2_module"
	
	dfr "resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "findFunctionByHash"

fnv1a.x64:
    load "../bin/apihash.x64.o"
        merge
     
    dfr "resolve" "fnv1a" "KERNEL32, NTDLL"
 
    redirect "hash_function" "fnv1a_function"
    redirect "hash_module"   "fnv1a_module"

	dfr "resolve_ext" "strings"

	preserve "KERNEL32$GetProcAddress" "findFunctionByHash"
