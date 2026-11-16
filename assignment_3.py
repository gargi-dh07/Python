# Write a program that takes a string from the user and prints the number of spaces in the string.

string = input("Enter a string: ")

count = 0

for i in string:
    if i == " ":
        count += 1

print("Number of spaces in the string:", count)

# Input two lists of integers from the user. Merge them into one list and sort the result.

list1 = []
list2 = []

n1 = int(input("Enter the number of elements in first list: "))

for i in range(n1):
    num = int(input("Enter a number: "))
    list1.append(num)

n2 = int(input("Enter the number of elements in second list: "))

for i in range(n2):
    num = int(input("Enter a number: "))
    list2.append(num)

# Merging both lists
result = list1 + list2

# Sorting the merged list
result.sort()

print("Merged and sorted list:", result)

# Given a list, print all elements that appear more than once in the list.

my_list = [1, 2, 3, 4, 2, 5, 3, 6, 1]

repeated = []

for i in my_list:
    if my_list.count(i) > 1 and i not in repeated:
        repeated.append(i)

print("Repeated elements:", repeated)

#Write a program to check whether two lists share no common elements 

list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9, 10]

common = False

for i in list1:
    if i in list2:
        common = True
        break

if common == False:
    print("The two lists have no common elements.")
else:
    print("The two lists have common elements.")