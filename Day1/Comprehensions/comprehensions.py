# Q1
# Create a list of squares of even numbers from 1 to 20 using list comprehension
result = [i**2 for i in range(1,21) if i%2==0]
print(result)

# Q2
# Convert this:
# Into a dictionary using dict comprehension where:
# key = word
# value = length of word
words = ["apple", "banana", "cherry"]
dict_word = {word:len(word) for word in words}
print(dict_word)

# Q3
# From a sentence:
# Create a set of unique words using set comprehension
sentence = "python is powerful and python is easy"
unique_words = {word for word in sentence.split()}
print(unique_words)
