# Q1
# Use a lambda function to:
# Sort a list of tuples based on second value
data = [("a", 3), ("b", 1), ("c", 2)]
sorted_data = sorted(data,key=lambda x:x[1])
print(sorted_data)

# Q2
# Write a lambda function to:
# Check if a number is even
is_even = lambda x: x%2==0
print(is_even(1))


# Q3
# Use map() with lambda to:
# Convert a list of temperatures from Celsius to Fahrenheit
celsius_list = [32,33,45,31,15]
conversion_list = list(map(lambda x: round(x*1.8+32,2), celsius_list))
print(conversion_list)