def print_decorator( callme ):
    def my_inner(*args, **kwargs):
        global print
        original_print = print

        def my_print( *args, **kwargs ):
            original_print( "before" )
            original_print( *args, **kwargs )
            original_print( "after" )


        print = my_print
        ret = callme( *args, **kwargs )
        print = original_print
        return ret

    return my_inner


def test():
    print( "Test senza modifica di print " )


@print_decorator
def test2():
    print( print )
    print( "Test decorato" )


test()
test2()
print("ciao")