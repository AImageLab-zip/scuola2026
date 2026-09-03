import functools

def sum(a,b):
    return a + b

print(functools.reduce(sum, [], 10))
one_plus_two = functools.partial(sum, 1, 2)

print(one_plus_two())


range_from_zero = functools.partial(range, 0)
myrange = range_from_zero(2)

number_list = range(-5, 5)
for e in filter(lambda x: x < 0, number_list):
    print(e)

out = list(filter(lambda x: x < 0, number_list))


