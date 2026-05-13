def logger(func):
    def wrapper():
        print("Calling", func.__name__)
        func()
        print("Done")
    return wrapper


def repeat(n):
    def decorator(func):
        def wrapper():
            for i in range(n):
                func()
        return wrapper
    return decorator


def require_positive(func):
    def wrapper(length, width):
        if length <= 0 or width <= 0:
            print("Error: numbers must be positive")
        else:
            func(length, width)
    return wrapper


@logger
def hello():
    print("Hello")


@logger
def bye():
    print("Bye")


@repeat(3)
def say_hello():
    print("Hello again")


@require_positive
def area(length, width):
    print("Area:", length * width)


# First repeat works, then logger works outside.
@logger
@repeat(2)
def test_function():
    print("Stacked decorators")


hello()
bye()

print("\nRepeat:")
say_hello()

print("\nPositive check:")
area(4, 5)
area(-4, 5)

print("\nStack:")
test_function()