# numbers = [1,2,3,4,5]
# print(numbers[0])

# adding number in eixsting list
# numbers.append(6)
# print(numbers)

# removing number from list
# numbers.remove(6)
# print(numbers)

# getting length of list
# print(len(numbers))

#check wheather the element is present in the list or not
# if 3 in numbers:
#     print("found")
# else:
#     print("not found")

# looping through the list
# for num in numbers:
#     print(num)

# problem 1- finding the largest number in the list (withound using max function)
numbers = [12, 45, 7, 89, 23, 56]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

print(largest)

# Problem 2 — Count even numbers

numbers = [10, 15, 22, 33, 40, 51, 60]
count = 0

for num in numbers:
    if num % 2 == 0:
        count += 1
print(count)

# Problem 3 — Find an element (search for 20)
numbers = [5, 12, 8, 20, 15, 30]

if 20 in numbers:
    print("element found")
else:
    print("element not found")