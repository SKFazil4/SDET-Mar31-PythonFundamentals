# Q1
# Add type hints to this function:

def add(a:int, b:int) -> int:
    return a + b


# Q2
# Write a function with:
# List of integers as input
# Returns a dictionary mapping number → square
def dict_mapped_num(num_list:list[int]) -> dict[int,int]:
    result = {}
    for i in num_list:
        result[i] = i**i
    return result


# Q3
# Use Optional and Union:
# Function takes int or None
# Returns str or None
def convert_input(input_val:int | None) -> str | None:
    if input_val is not None:
        return str(input_val)
    return None

print(convert_input(3))