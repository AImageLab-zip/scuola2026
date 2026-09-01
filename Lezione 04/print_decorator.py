import builtins
import functools


def print_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print_originale = builtins.print

        def print_unimore(*a, **kw):
            print_originale("UNIMORE")
            print_originale(*a, **kw)
            print_originale("UNIMORE")

        builtins.print = print_unimore
        ret = func(*args, **kwargs)
        builtins.print = print_originale
        return ret

    return wrapper


@print_decorator
def funzione_decorata():
    print("Ciao")
    print("Sono", "un", "test")
    return 42


def funzione_normale():
    print("Io non sono decorata")


if __name__ == "__main__":
    funzione_normale()
    risultato = funzione_decorata()
    funzione_normale()
    print("Valore di ritorno:", risultato)
