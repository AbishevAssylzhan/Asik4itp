import time


def log_call(func):
    def wrapper():
        print("Function was called:", func.__name__)
        return func()
    return wrapper


def timer(func):
    def wrapper():
        start = time.time()
        result = func()
        end = time.time()

        print("Time:", end - start)
        return result
    return wrapper