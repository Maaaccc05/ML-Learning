""" Palidrome Number """

'''n = int(1221)
num = n
result = 0

while num > 0:
    ld = num % 10
    result = (result * 10) + ld
    num = num // 10

if n == result:
    print("The number is Palindrome")
else:
    print("The number is not Palindrome")'''

""" Armstrong Number """

'''n = int(153)
num = n
total = 0

nod = len(str(n))

while num > 0:
    ld = num % 10
    total = total + (ld ** nod)
    num = num // 10

if total == n:
    print("The Number is Armstrong")

else:
    print("The Number is not Armstrong Number")'''

"""Multiplication"""
'''num = int(input("enter your number"))

for i in range(1, 11):
  print(f"{num} * {i} =",num * i)'''

"""To print odd and even numbers"""
'''for i in range(1 , 101):
    if i % 2 == 0:
        print(i ,"is Even")
    else:
        print(i ,"is odd")'''


""" Sum of even numbers """

'''total = 0
for i in range(1, 101):
    if i % 2 == 0:
        total = total + i

print("The sum of even numbers from 1 to 100 is:", total)'''

""" Find the largest number """

'''numbers = [14, 7, 92, 3, 58, 41]
max_num = numbers[0] # Works For negative Numbers also you can keep max_num = 0 but it's for positive numbers

for n in numbers:

    if n > max_num:
        max_num = n

print(max_num)'''

""" Count the vowels """

'''sentence = (input("Enter Sentence: ")).lower()

vowels = 0

for ch in sentence:
    if ch in "aeiou":
        vowels = vowels + 1

print(vowels)'''

'''def count_vowels(text):

    vowels = 0

    for ch in text.lower():
        if ch in "aeiou":
            vowels = vowels + 1

    return vowels

print(count_vowels("Hello World"))  
print(count_vowels("HELLO"))        
print(count_vowels("rhythm"))'''

""" A function with a decision in it """
'''def is_palindrome(word):
    lower_word = word.lower()
    reversed_word = lower_word[::-1]

    return lower_word == reversed_word

print(is_palindrome("Level"))
print(is_palindrome("Hello"))
print(is_palindrome("madam"))'''

""" Average of a list """

def average(numbers):

    total = 0

    for i in numbers:
        if i == 0:
            print("Cannot divide by 0 number ")
        else:
            total = total + i
    
    mean = total/len(numbers)
        
    return mean

        


# print(average([10, 20, 30]))        # 20.0
# print(average([4, 8, 6, 2]))        # 5.0
# print(average([-5, 5]))             # 0.0
print(average([]))