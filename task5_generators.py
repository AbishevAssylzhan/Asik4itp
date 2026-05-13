import sys


def squares(n):
    for i in range(1, n + 1):
        yield i * i


def natural_numbers():
    number = 1
    while True:
        yield number
        number = number + 1


def read_words(text):
    words = text.split()

    for word in words:
        yield word


print("Squares:")
for x in squares(5):
    print(x)


print("\nNatural numbers:")
gen = natural_numbers()

for i in range(10):
    print(next(gen))


print("\nWords:")
text = "Python is easy to learn"

for word in read_words(text):
    print(word)


print("\nMemory:")
n = 1000000

gen_version = (i * i for i in range(n))
list_version = [i * i for i in range(n)]

print("Generator size:", sys.getsizeof(gen_version))
print("List size:", sys.getsizeof(list_version))

# Generator uses less memory because it gives values one by one.
# List uses more memory because it stores all values.