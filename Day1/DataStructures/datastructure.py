# Q1
# You are given a list of integers.
# Remove duplicates
# Return a sorted list in descending order

nums = [4, 2, 7, 2, 4, 9, 1]
given_nums = sorted(list(set(nums)), reverse=True)
print(given_nums)

#Q2
#Given a dictionary of students and their marks:
#Find all students who scored less than 50
#Return their names as a list

marks = {"Alice": 78, "Bob": 45, "Charlie": 88, "David": 45}
lower_mark_students = []
for student, mark in marks.items():
    if mark < 50:
        lower_mark_students.append(student)
print(lower_mark_students)


# Q3
# Write a function that:
# Takes a list of words
# Returns a dictionary where keys are word lengths and values are lists of words with that length
# Example:
example_list = ["hi", "hello",'bye', "hey"]
def return_dict(eg_list):
    result = dict()
    for word in eg_list:
        word_len = len(word)
        if word_len not in result:
            result[word_len] = []
        result[word_len].append(word)

    return result

print(return_dict(example_list))