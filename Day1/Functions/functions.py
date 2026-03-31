# Q1
# Write a function that:
# Accepts any number of positional arguments
# Returns their sum

def args_sum(*args):
    return sum(args)

print(args_sum(1,2,3))

# Q2
# Write a function that:
# Accepts **kwargs
# Prints keys and values in this format:
# key -> value
def key_value_format(**kwargs):
    for key, value in kwargs.items():
        print(key,'->',value)

key_value_format(name="fazil",age="23",role="software engineer")

# Q3
# Write a function:
# Takes *args (numbers) and **kwargs (like operation="sum" or "max")
# Performs operation based on kwargs
# Example:

def make_operation(*args, **kwargs):
    operation = kwargs["operation"]
    print(operation(args))

make_operation(1, 2, 3, operation=max)