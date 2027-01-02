class NumberSequence:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 1
        return value


numbers = NumberSequence(3)

for number in numbers:
    print(number)

# never executes iterator exhausted
for number in numbers:
    print(number)

# split iterable and iterator implementation
class NumberIterator:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 1
        return value


class NumberIterable:
    def __init__(self, limit):
        self.limit = limit

    def __iter__(self):
        return NumberIterator(self.limit)


numbers = NumberIterable(3)

for outer in numbers:
    print("Outer:", outer)

    for inner in numbers:
        print(f"Inner: {inner}", end=",")
    print()
