#
# Is this a loader? Nope! Straight to PIC! This demonstrates how to act on an arbitrary PICO
# and turn it into PIC. 
#

capability.x86:
	push $OBJECT
		make coff +optimize +mutate +disco +regdance +blockparty

		# apply our PIC service module to this object. This will set dfr/fixbss/fixptrs
		# and merge in code to implement them
		run "services.spec"

		# add alternative api hashes support
		call "apihash.spec" %apihash

		# merge the Tradecraft Garden Library into our PIC
		mergelib "../../libtcg/libtcg.x86.zip"

		export

capability.x64:
	push $OBJECT
		make coff +optimize +mutate +disco +regdance +blockparty
		
		run "services.spec"
		
		call "apihash.spec" %apihash
		
		mergelib "../../libtcg/libtcg.x64.zip"

		export

x86:
    # capability is a callable label to build our capability COFF and put it on the stack
    .capability
        # we're making a COFF again, but using +disco to randomize function order
        make coff +disco +regdance +blockparty
 
        # get rid of symbols from our capability
        strip "_ParseDLL, _findFunctionByHash, _isForwardedFunction, _findModuleByHash, _GetDataDirectory, _resolve, _resolve_ext"
        strip "_hash_module, _hash_function, _sdbm_module, _sdbm_function, _fnv1a_module, _fnv1a_function, _djb2_module, _djb2_function"
 
        # let's load object(s) from one or more programs and merge them in.
        load "../bin/mixin.x86.o"
            merge
 
        export
 
x64:
    .capability
        # +unwind is x64 only, generates .pdata and .xdata sections for this COFF
        make coff +unwind +disco +regdance +blockparty
 
        load "../bin/mixin.x64.o"
            merge
 
        strip "ParseDLL, findFunctionByHash, isForwardedFunction, findModuleByHash, GetDataDirectory, resolve, resolve_ext"
        strip "hash_module, hash_function, sdbm_module, sdbm_function, fnv1a_module, fnv1a_function, djb2_module, djb2_function"

        export
