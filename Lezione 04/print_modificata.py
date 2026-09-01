import builtins

print_originale = builtins.print 
def print_unimore(*args, **kwargs):
    print_originale("UNIMORE")
    print_originale(*args, **kwargs)

    if "end" in kwargs and \
        isinstance(kwargs["end"], str) and \
        kwargs["end"][-1] != "\n":
        print_originale()

    print_originale("UNIMORE")

builtins.print = print_unimore

print("Ciao")
print("Sono", "un", "test")
print("Sono", "un", "test", sep="-", end="pippo\n")

