# Q1
# Write a decorator that:
# Prints "Function started" before execution
# Prints "Function ended" after execution


def simple_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)
        print("Function ended")
        # return result
    return wrapper


@simple_decorator
def say_hello():
    print("Hello!")

# say_hello()


# Q2
# Create a decorator @timer that:
# Measures execution time of a function
# Prints the time taken

import time


def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()
        print(f"Time taken: {end_time - start_time:.6f} seconds")

        return result

    return wrapper


@timer
def slow_function():
    time.sleep(2)


# slow_function()

# Q3
# Write a decorator that:
# Accepts arguments (e.g., @repeat(n=3))
# Runs the function n times

def repeat(n=1):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(n=3)
def greet():
    print("Hello!")

greet()