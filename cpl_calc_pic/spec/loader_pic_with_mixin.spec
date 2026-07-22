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
        make pic +gofirst +disco +shatter +regdance +blockparty
 
        # let's load object(s) from one or more programs and merge them in.
        load "../bin/mixin.x86.o"
            merge
 
        export
 
x64:
    .capability
        # +unwind is x64 only, generates .pdata and .xdata sections for this COFF
        make pic +gofirst +disco +shatter +regdance +blockparty
 
        load "../bin/mixin.x64.o"
            merge
 
        export
