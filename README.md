# Crystal Palace Pop a Calc

Check out the blog post - https://kerekesha.com/blog/pop-a-calc-the-crystal-palace-way

## Building

Download and unpack the [Tradecraft Garden Library](https://tradecraftgarden.org/download/tcg-latest.tgz).

Go to `cpl_calc_pic` and run `make clean; make all`.

In the `out` folder you'll have your PICs and COFFs.

You can run them with your favourite loader.

## Injectionless execution

As an example of injectionless execution two primitives are provided:
- `baser` - to link a COFF file into a base code
- `func_loader` - to run the shellcode in the `.text` section using a function pointer
