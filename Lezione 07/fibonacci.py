class FibonacciGen:
    def __init__(self, n=None):
        self._n = n
        self._count = 0
        self._current = 0
        self._next = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._n is None or self._count < self._n:
            item = self._current
            self._current, self._next = self._next, self._current + self._next
            self._count += 1
            return item
        else:
           raise StopIteration


# it = iter(FibonacciGen())
# for e in range(10):
#     print(next(it))

# it = iter(FibonacciGen())
# next_item = next(it)
# while next != 32:
#     print(next_item)
#     next_item = next(it)


# fib_succ = list(FibonacciGen())
# pass