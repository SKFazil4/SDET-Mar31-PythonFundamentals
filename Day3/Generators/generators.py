# Q1
# Write a generator function that:
# Yields numbers from 1 to n

def get_numbers(num):
    for i in range(1,num+1):
        yield i

for i in get_numbers(3):
    print(i)


# Q2
# Create a generator for Fibonacci sequence up to n terms

def fibonacci_series(n):
    a,b = 0,1
    for _ in range(n):
        yield a
        a, b = b, a + b

for i in fibonacci_series(5):
    print(i)
