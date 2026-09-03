from typing import overload

class MyRange:
    # def __init__(self, start, stop=None, step=1):
    #     if stop is None:
    #         start, stop = 0, start
    #     if step == 0:
    #         raise ValueError("MyRange() arg 3 must not be zero")
    #     self._start = start
    #     self._stop = stop
    #     self._step = step
    #     self._current = start

    @overload
    def __init__(self, stop: int) -> None: ...

    @overload
    def __init__(self, start: int, stop: int, step: int = 1) -> None: ...

    def __init__(self, *args: int) -> None:
        s = slice(*args)
        self._start = 0 if s.start is None else s.start
        self._stop = s.stop
        self._step = 1 if s.step is None else s.step
        if self._step == 0:
            raise ValueError("MyRange() arg 3 must not be zero")
        self._current = self._start

    def __iter__(self):
        return self

    def __next__(self):
        if (self._step > 0 and self._current < self._stop) or \
           (self._step < 0 and self._current > self._stop):
            item = self._current
            self._current += self._step
            return item
        else:
            raise StopIteration


for e in MyRange(5):
    print(e)

for e in MyRange(2, 10, 3):
    print(e)

for e in MyRange(10, 0, -2):
    print(e)
