class Countdown:
    def __init__(self, start):
        self.number = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.number < 0:
            raise StopIteration

        result = self.number
        self.number = self.number - 1
        return result


class EvenNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.number = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.number >= self.limit:
            raise StopIteration

        result = self.number
        self.number = self.number + 2
        return result


class FibonacciIterator:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration

        result = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count = self.count + 1
        return result


print("Countdown:")
for x in Countdown(5):
    print(x)


print("\nEven numbers:")
for x in EvenNumbers(10):
    print(x)

print(list(EvenNumbers(10)))


print("\nFibonacci:")
for x in FibonacciIterator(7):
    print(x)


print("\nManual next:")
it = Countdown(2)

try:
    print(next(it))
    print(next(it))
    print(next(it))
    print(next(it))
except StopIteration:
    print("Iterator finished")