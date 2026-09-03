def generate_integers(n):
    i = 0
    while i < n:
        yield i
        i += 1

class GenerateIntegers():
    def __init__(self):
        self._current = 0

    def __iter__(self):
        return self

    def __next__(self):
        item = self._current 
        self._current += 1
        return item

# for e in GenerateIntegers():
#     print(e)

gen = generate_integers()

# while True:
#     print(next(gen))

for e in gen:
    print(e)
