def foo(a = [1, 2, 3]):
    a.append(4)
    print(a)

foo()
foo()

other_name = foo

other_name.__defaults__ = ([5, 6, 7],)

foo()
# foo()




