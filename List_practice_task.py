'''
PYTHON PRACTICE TASKS
Topic: List, For Loop, and Conditional Statements

Instructions:
- Create each list only once.
- After creating a list, perform all the related operations on the same list.
- Do not create a new list for every question.
- Use for loops and conditional statements wherever required.
- Write separate Python programs for each task, unless a task says to continue using the previous result.

SECTION A: CITY LIST

Create the following list once:

cities = ["Mumbai", "Solapur", "Nagpur", "ltur", "Nashik", "Amravati", "Kolhapur", "Satara"]

1. Print the complete list of cities.
2. Add "Pune" before "Solapur".
3. Delete "Nagpur" from the list.
4. Replace "ltur" with "Latur".
5. Access and print the first four cities.
6. Print the last three cities using slicing.
7. Print each city on a separate line using a for loop.
8. Print only the cities whose names contain more than six characters.
9. Count and print how many cities contain the letter "a" (case-insensitive).
10. Print "Major City" for Pune and Mumbai, and print "Other City" for every other city using a for loop and conditional statements.

SECTION B: NUMBER LIST

Create the following list once:

numbers = [12, 7, 24, 15, 8, 31, 18, 5, 40, 11]

11. Print all numbers from the list using a for loop.
12. Print only the even numbers.
13. Print only the odd numbers.
14. Calculate and print the sum of all numbers without using sum().
15. Calculate and print the total of even numbers only.
16. Count and print how many numbers are greater than 15.
17. Print the numbers divisible by 3.
18. Print the square of every number.
19. Find and print the largest number without using max().
20. Calculate the sum of even numbers and odd numbers separately, then print both totals.

SECTION C: EXTRA PRACTICE CHALLENGE

Use the same numbers list from Section B. Do not create another list.

Challenge 1. Print "High" for numbers greater than or equal to 20, "Medium" for numbers from 10 to 19, and "Low" for numbers below 10.
Challenge 2. Count how many numbers are even and how many are odd.
Challenge 3. Print only numbers that are divisible by both 2 and 3.
Challenge 4. Calculate the product of all numbers without using a built-in product function.

Note:
- Use list methods such as insert(), remove(), and index assignment where appropriate.
- Use if, elif, else, and for loops for the relevant tasks.
- Do not use list comprehension for these exercises.
'''

cities = ["Mumbai", "Solapur", "Nagpur", "ltur", "Nashik", "Amravati", "Kolhapur", "Satara"]

# Print the complete list of cities.
print(f"complete list of cities {cities}")
print('-'*70)

# Add "Pune" before "Solapur"..
a=cities.insert(1,("Pune"))
print(f"Pune befor solapur: \n{cities}")
print('-'*70)

# Delete "Nagpur" from the list.
cities.remove("Nagpur")
print(f"Delete Nagpur from the list: \n{cities}")
print('-'*70)

# Replace "ltur" with "Latur"
cities[3]="Latur"
print(f"Replace ltur with Latur: \n{cities}")
print('-'*70)

# Access and print the first four cities.
print(f"Access and print the first four cities: \n{cities[0:5:]}")
print('-'*70)

#  Print the last three cities using slicing.
print(f" Print the last three cities using slicing.: \n{cities[-1:-4:-1]}")
print('-'*70)

# Print each city on a separate line using a for loop.
for i in cities:
    print({i})
print("-"*70)

#  Print only the cities whose names contain more than six characters.
for i in cities:
    if len(i)>6:
        print(f"cities whose names contain more than six characters: \n{i}")
print("-"*70)


# Count and print how many cities contain the letter "a" (case-insensitive).
count=0
for i in cities:
    if i.count('a'):
        count+=1
print(f"cities contain the letter a: {count}")

#  Print "Major City" for Pune and Mumbai, and print "Other City" for every other city using a for loop and conditional statements.



# Number list
numbers = [12, 7, 24, 15, 8, 31, 18, 5, 40, 11]
# Print "High" for numbers greater than or equal to 20, "Medium" for numbers from 10 to 19, and "Low" for numbers below 10.
print('-'*70)
for i in numbers:
   
    if i>=20:
        print(f'{i} High')
    elif i>10 and i<19:
        print(f'{i} Medium')
    else:
        print(f"{i} low")
print('-'*70)

# Print only the even numbers.
for i in numbers:
    if i%2==0:
        print(f"Even number {i}")

print('-'*70)
# Print only the odd numbers.
for i in numbers:
    if i%2==1:
        print(f"Odd number {i}")

print('-'*70)

# Calculate and print the sum of all numbers without using sum().
total=0
for i in numbers:
    total+=i
print(f"print the sum of all numbers: {total}")
print('-'*70)

# Calculate and print the total of even numbers only.
e_total=0
for i in numbers:
    if i%2==0:
        e_total+=1
print(f"total of even numbers: {e_total}")
print('-'*70)

# Count and print how many numbers are greater than 15.
greater=0
for i in numbers:
    if i>15:
        greater+=1
print(f"total of even numbers: {greater}")
print('-'*70)

# Print the numbers divisible by 3.
for i in numbers:
    if i%3==0:
        print(f" numbers divisible by 3:{i}")
print('-'*70)

#  Print the square of every number.
for i in numbers:
    print(f"Square of {i} is {i**2}")
print('-'*70)

# Find and print the largest number without using max().
n=numbers[0]
for i in  numbers:
    if i>=n:
        n=i
print(f"largest number: {n}")
print('-'*70)

# Calculate the sum of even numbers and odd numbers separately, then print both totals.
odd=0
even=0
for i in numbers:
    if i%2==0:
        even+=i
    else:
        odd+=i
print(f"Odd: {odd} | even: {even}")
print('-'*70)

# Print "High" for numbers greater than or equal to 20, "Medium" for numbers from 10 to 19, and "Low" for numbers below 10.
for i in numbers:
   
    if i>=20:
        print(f'{i} High')
    elif i>10 and i<19:
        print(f'{i} Medium')
    else:
        print(f"{i} low")
print('-'*70)

# Count how many numbers are even and how many are odd.
odd=0
even=0
for i in numbers:
    if i%2==0:
        even+=1
    else:
        odd+=1
print(f"Odd: {odd} | even: {even}")
print('-'*70)

# Print only numbers that are divisible by both 2 and 3.
for i in numbers:
    if i%2==0 and i%3==0:
        print(f"numbers that are divisible by both 2 and 3: {i}")
print('-'*70)

#  Calculate the product of all numbers without using a built-in product function.
product=1
for i in numbers:
    product*=i
print(product)




