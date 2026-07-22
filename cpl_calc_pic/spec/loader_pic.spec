#
# Is this a loader? Nope! Straight to PIC! This demonstrates how to act on an arbitrary PICO
# and turn it into PIC. 
#

x86:
	push $OBJECT
		make pic +gofirst +optimize +mutate +disco +shatter +regdance +blockparty

		# apply our PIC service module to this object. This will set dfr/fixbss/fixptrs
		# and merge in code to implement them
		run "services.spec"

		# add alternative api hashes support
		call "apihash.spec" %apihash

		# merge the Tradecraft Garden Library into our PIC
		mergelib "../../libtcg/libtcg.x86.zip"

		export

x64:
	push $OBJECT
		make pic +gofirst +optimize +mutate +disco +shatter +regdance +blockparty
		
		run "services.spec"
		
		call "apihash.spec" %apihash
		
		mergelib "../../libtcg/libtcg.x64.zip"

		export
