#Variables and Data Types
print(f"\n\tVariables and Data Types\n\n")

#1. Create a variable to store your name and print it.
name = "Yusuf"
print(f"1. My name is {name}\n")

#2. Write a program to swap values of two variables.
a2 = "alpha"
b2 = "beta"
print(f"2. Before swapping: a: {a2} b: {b2}")
temp = a2
a2 = b2
b2 = temp
print(f"   After swapping: a: {a2} b: {b2}\n")

#3. Convert a float to an integer and print the result.
f3 = 50.02
i3 = int(f3)
print(f"3. The float: {f3} is converted to int: {i3}\n")

#4. Take user input and check if it is a string, integer, or float.
input4 = input("4. Enter a text: ").strip()
def checktype(input):
    try:
        i4 = int(input)
        return "Integer"
    except ValueError:
        pass
    try:
        f4 = float(input)
        return "Float"
    except ValueError:
        pass
    return "String"

print(f"\tYou have enter a(an) {checktype(input4)}\n")

#5. Write a program to calculate the area of a circle (given radius)
try:
    r5 = float(input("5. Enter the radius of the circle: ").strip())
except ValueError:
        print("Invalid input. Please enter a valid number.")

radius = 3.142 * (r5**2)
print(f"\tThe radius is: {radius}")


#Conditional Statements and Loops
print(f"\n\tConditional Statements and Loops\n\n")

#1. Write a program to check if a number is positive, negative, or zero.
def num_check(num):
    if num > 0:
        return f"{num} is positive"
    elif num == 0:
        return f"{num} is zero"
    else:
        return f"{num} is negative"
try: 
    cinput1 = int(input(f"1. Enter a number: ").strip())
    print(f"\t{num_check(cinput1)}\n")
except ValueError:
        print("Invalid input. Please enter a valid number.")

#2. Print the first 10 even numbers using a `for` loop.
print(f"2. Print the first 10 even numbers using a for loop.")
for i in range(1, 10+1):
    print(i*2, end=" ")
print()

#3. Ask the user for a number and check if it is divisible by both 3 and 5.
def div_3_5(num):
    if num % 3 == 0 and num % 5 == 0:
        return print(f"{num} is divisible by both 3 and 5")
    else:
        return print(f"{num} is NOT divisible by both 3 and 5")
try:
    cinput3 = int(input("3. Enter a number :"))
    div_3_5(cinput3)
    print()
except ValueError:
        print("Invalid input. Please enter a valid number.")

#4. Write a program that prints the factorial of a number using a loop.
def factorial(num):
    if num > 0:
        fact = 1
        for i in range(1, num+1):
            fact *= i
        print(f"Factorial of {num} is {fact}")
    elif num == 0:
         print(f"Factorial of {num} is 1")
    else:
        print(f"Invalid number! number can only be a non-negative value")
try:
    cinput4 = int (input("4. Enter a number:"))
    factorial(cinput4)
    print()
except ValueError:
        print("Invalid input. Please enter a valid number.")

#5. Print all numbers from 1 to 100 that are divisible by 7.
print("5. Numbers from 1 to 100 that are divisible by 7")
for i in range(1, 100+1):
    if i % 7 == 0:
         print(i, end=" ")
print()

#Functions
print(f"\n\tFunctions\n\n")

#1. Write a function that returns the square of a number.
def square_num(num):
    return print(f"The square of {num} is {num**2}")

try:
    finput1 = int(input("1. Enter a number: "))
    square_num(finput1)
    print()
except ValueError:
     print("Invalid input. Please enter a valid number.")

print()

#2. Create a function that checks if a number is prime.
def is_prime(num):
    if num <= 1: return False
    if num == 2: return True
    if num % 2 == 0: return False

    i = 3
    while i * i <= num:
        if num % i == 0: return False
        i += 2  #skip every even number after 3
    return True

print("2. Function that checks if a number is prime.(betwen 1 and 100)")
for i in range(1, 101):
    if is_prime(i):
        print(f"{i} is a prime number")
print()

#3. Define a function to return the maximum of three numbers.
def max_of_3(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
    
sm = 10
md = 20
bg = 30
print("3. Define a function to return the maximum of three numbers")
print(f"\tmax value in (10,20,30) is {max_of_3(sm,md,bg)}")
print(f"\tmax value in (10,30,20) is {max_of_3(sm,bg,md)}")
print(f"\tmax value in (30,20,10) is {max_of_3(md,bg,sm)}")
print()

#4. Write a recursive function to calculate factorial.
def recursive_fact(n):
    if n == 0 or n == 1:
        return 1
    return n * recursive_fact(n -1)

f4input = 5
print(f"4. Factorial(recursive) of {f4input} is: {recursive_fact(f4input)}")
print()

#5. Create a function that takes a string and returns the number of vowels
def num_of_vowels(text):
    text = text.lower()
    count = 0
    vowels = "aeiou"
    for c in text:
        if c in vowels:
            count += 1
    print(f"5. There are {count} vowel(s) in {text}: ")

num_of_vowels("this is a vowel test")
print()

#Data Collections
print("\n\tData Collections\n\n")

#Lists
print("List\n")

#1. Create a list of 5 numbers and print their sum.
l = [1,2,3,4,5]
sum = 0
for i in l: sum = sum + i
print("1. Create a list of 5 numbers and print their sum.")
print(f"\tThe sum of the list:{l} is: {sum}")

#2. Append an item to a list and remove an element.
print("2. Append an item to a list and remove an element.")
l.append(9)
print(f"\t9 has been appended to the list: {l}")
l.remove(4)
print(f"\t4 has been removed from the lsit:{l}")
print()

#3. Sort a list in descending order.
print("3. Sort a list in descending order.")
l.sort(reverse=True)
print(f"\tThe is list:{l} has been sort in descending order")
print()

#4. Count how many times an element appears in a list.
print("4. Count how many times an element appears in a list.")
count_list = l.count
print(f"\tThere are {count_list} element in the list:{l}")
print()

#5. Write a function that takes a list and returns a new list with only the even numbers.
def even_list(lt):
    nl = []
    for i in lt:
        if i % 2 == 0:
            nl.append(i)
    return nl

print("5. Write a function that takes a list and returns a new list with only the even numbers.")
main_list = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
print(f"\tOriginal list:{main_list} \n\tafter passing through funcion:{even_list(main_list)}")
print()

#Tuples
print("\tTuples\n")

#1. Create a tuple with at least 4 items and access the second item.
t4 = ("apple", "berry", "corn", "date")
print("1. Create a tuple with at least 4 items and access the second item.")
print(f"\tThe second item in this tuple:{t4} is {t4[1]}")
print()

#2. Convert a list to a tuple.
li = ["apple", "berry", "corn", "date", "egg", "fish"]
tu = tuple(li)
print("2. Convert a list to a tuple.")
print(f"\tThe list:{li} has been converted to a tuple:{tu}")
print()

#3. Write a function that returns the first and last elements of a tuple.
def first_and_last(t):
    return (t[0], t[-1])

print(f"3. The first and last item in this tuple:{tu} is {first_and_last(tu)}")
print()

#4. Check if an element exists in a tuple.
print("4. Check if an element exists in a tuple.")
c4 = "corn"
print(f"\tIs {c4}  in this tuple:{t4} - {'Yes' if c4 in t4 else 'No'}")
print()

#5. Use tuple unpacking to assign values to multiple variables
print("5. Use tuple unpacking to assign values to multiple variables")
a,b,c,d = t4
print(f"\tTuple: {t4}\n\ta: {a}\n\tb: {b}\n\tc: {c}\n\td: {d}")
print()

#Sets
print("\tSets\n")
#1. Create two sets and find their intersection.
print("1. Create two sets and find their intersection.")
A = {1, 2, 3, 4}
B = {3, 4, 5, 6} 
intersection = A & B # or A.intersection(B) 
print(f"\tSet A:{A} and B:{B} intersect at :{intersection}") # {3, 4}
print()

#2. Add a new element to a set.
print("2. Add a new element to a set.")
A = {1, 2, 3} 
print("\tSet A before:{A} ") 
A.add(4) 
print("\tSet A after adding 4 :{A} ") # {1, 2, 3, 4}
print()

#3. Remove duplicates from a list using a set.
print("3. Remove duplicates from a list using a set.")
numbers = [1, 2, 2, 3, 4, 4, 5] 
unique_numbers = list(set(numbers)) 
print(f"\tOriginal set:{numbers}\n\tUnique set:{unique_numbers}") # order may vary

#4. Check if one set is a subset of another.
print("4. Check if one set is a subset of another.")
A = {1, 2} 
B = {1, 2, 3, 4} 
print(f"\tIs set A:{A} a subset of set B:{B} - {A.issubset(B)}") # True
print()

#5. Find the union and difference of two sets.
print("5. Find the union and difference of two sets.")
A = {1, 2, 3} 
B = {3, 4, 5} 
union_set = A | B # or A.union(B) 
difference_set = A - B # or A.difference(B)
print(f"\tset A:{A} set B:{B}") 
print(f"\tunion of both sets:{union_set}") # {1, 2, 3, 4, 5} 
print(f"\tdifference in sets:{difference_set}") # {1, 2}
print()

#Dictionaries
print("\tDictionaries\n")

#1. Create a dictionary to store the name and age of 3 people.
print("1. Create a dictionary to store the name and age of 3 people.")
people = {
    "John": 20, 
    "Mathew": 35, 
    "Clara": 19
    }
print(f"\tDictionaries:{people}\n")

#2. Access the value of a key from a dictionary.
print("2. Access the value of a key from a dictionary.")
aJohn = people.get("John")
print(f"\tGet age of John : {aJohn}\n")

#3. Add a new keyvalue pair to a dictionary.
print("3. Add a new keyvalue pair to a dictionary.")
people["Diana"] = 28  
print(people)

#4. Write a function that counts the frequency of characters in a string using a dictionary.
def char_frequency(text):
    freq = {}
    for char in text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    return freq

print(char_frequency("hello"))
print()

#5. Merge two dictionaries into one.
print("5. Merge two dictionaries into one.")
dict1 = {"a": 1, "b": 2} 
dict2 = {"b": 3, "c": 4} 
merged = dict1 | dict2 
print(f"\tDictionary A:{dict1} and B:{dict2}")
print(f"\tMerge using | :{merged}") # {'a': 1, 'b': 3, 'c': 4}

dict1 = {"a": 1, "b": 2} 
dict2 = {"b": 3, "c": 4} 
dict1.update(dict2) 
print(f"\tMerge using update(): {dict1}\n") # {'a': 1, 'b': 3, 'c': 4}

#Algorithmic Thinking
print("\tAlgorithmic Thinking")

#1. Write a program to find all the prime numbers between 1 and 50.
def is_prime(num):
    if num <= 1: return False
    if num == 2: return True
    if num % 2 == 0: return False

    i = 3
    while i * i <= num:
        if num % i == 0: return False
        i += 2  #skip every even number after 3
    return True

print("1. Write a program to find all the prime numbers between 1 and 50.")
for i in range(1, 50+1):
    if is_prime(i):
        print({i}, end=" ")
print("\n")

#2. Reverse a string without using builtin functions.
text = "Reverse this string"
newtext = ""
i = len(text) -1
while i >= 0:
    newtext += text[i]
    i -= 1

print(f"\tOrginal text: \"{text}\"\n\tReverse text: \"{newtext}\"\n")

#3. Find the second largest number in a list.
print("3. Find the second largest number in a list.")
numbers = [10, 4, 8, 20, 15] 
largest = second = float('-inf') 
for n in numbers: 
    if n > largest: 
        second = largest 
        largest = n 
    elif largest > n > second: 
        second = n 
print(f"\t{second} is the second largest number in this list:{numbers}\n") # 15

#4. Write a program to count the number of words in a sentence.
print("4. Write a program to count the number of words in a sentence.")
sentence = "This is a sentence to count" 
words = sentence.split() 
print(f"\tThere are {len(words)} word(s) in this sentence:\"{sentence}\"\n") # 5

#5. Check if two strings are anagrams of each other
print("5. Check if two strings are anagrams of each other")
#learn other methods to do find anagrams
def are_anagrams(a, b):
    a = a.replace(" ", "").lower()
    b = b.replace(" ", "").lower()

    if len(a) != len(b): return False
    if sorted(a) != sorted(b): return False
    return True

ta = "listen"
tb = "silent"
print(f"Are \"{ta}\" and \"{tb}\" anagrams of each other - {"Yes" if are_anagrams(ta,tb) else "No"}\n")

