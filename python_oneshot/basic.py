# Palidrome Number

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

# Armstrong Number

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

# Multiplication
'''num = int(input("enter your number"))

for i in range(1, 11):
  print(f"{num} * {i} =",num * i)'''

# To print odd and even numbers

'''for i in range(1 , 101):
    if i % 2 == 0:
        print(i ,"is Even")
    else:
        print(i ,"is odd")'''


# Sum of even numbers

'''total = 0
for i in range(1, 101):
    if i % 2 == 0:
        total = total + i

print("The sum of even numbers from 1 to 100 is:", total)'''

# Find the largest number

'''numbers = [14, 7, 92, 3, 58, 41]
max_num = numbers[0] # Works For negative Numbers also you can keep max_num = 0 but it's for positive numbers

for n in numbers:

    if n > max_num:
        max_num = n

print(max_num)'''

# Count the vowels 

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

# A function with a decision in it 
'''def is_palindrome(word):
    lower_word = word.lower()
    reversed_word = lower_word[::-1]

    return lower_word == reversed_word

print(is_palindrome("Level"))
print(is_palindrome("Hello"))
print(is_palindrome("madam"))'''

# Another Version
'''def is_palindrome(word):

    word = word.lower()
    reversed_word = word[::-1]

    if word == reversed_word:
        return True
    else:
        return False

print(is_palindrome("madam"))   # True
print(is_palindrome("hello"))   # False
print(is_palindrome("Level"))   # True'''

# Average of a list

'''def average(numbers):

    total = 0

    for i in numbers:
        total = total + i
    
    if len(numbers) == 0:
        return 0
    mean = total/len(numbers)
        
    return mean

print(average([10, 20, 30]))       
print(average([4, 8, 6, 2]))       
print(average([-5, 5]))             
print(average([]))'''

# Word counter 

'''def count_words(sentence):

    split_sentence = sentence.split()
    word = 0

    for i in split_sentence:
        word = word + 1

    return word

print(count_words("the cat sat on the mat"))   # 6
print(count_words("hello"))                    # 1
print(count_words(""))                         # 0'''


# get_evens(numbers) returns a new list with only the even numbers 

'''def get_evens(numbers):

    result = []

    for i in numbers:
        if i % 2 == 0:
            result.append(i)

    return result

print(get_evens([1, 2, 3, 4, 5, 6]))   # [2, 4, 6]
print(get_evens([7, 9, 11]))           # []
print(get_evens([]))                   # []'''

# Filter with a second parameter

'''def long_words(words, min_length):
    updated = []
    for word in words:
        # length = len(word)
        if len(word) >= min_length:
            updated.append(word)

    return updated

            
print(long_words(["cat", "elephant", "dog", "giraffe"], 5))   # ['elephant', 'giraffe']
print(long_words(["a", "to", "it"], 3))                       # []
print(long_words([], 4))                                      # []'''

# Dictionary
'''def count_letters(text):
    result = {}
    for letter in text:
        if letter in result:
            result[letter] = result[letter] + 1
        else:
            result[letter] = 1
    return result


print(count_letters("hello"))   # {'h': 1, 'e': 1, 'l': 2, 'o': 1}
print(count_letters("aab"))     # {'a': 2, 'b': 1}
print(count_letters(""))        # {}'''

# Word frequency
'''def word_frequency(sentence):
    result = {}
    split_word = sentence.split()

    for word in split_word:
        if word in result:
            result[word] = result[word] + 1
        else:
            result[word] = 1

    return result

print(word_frequency("the cat and the dog"))   # {'the': 2, 'cat': 1, 'and': 1, 'dog': 1}
print(word_frequency("hi hi hi"))               # {'hi': 3}
print(word_frequency(""))                       # {}'''

# Most common word
'''def most_common_word(sentence):
    result = {}
    split_word = sentence.split()

    for word in split_word:
        if word in result:
            result[word] = result[word] + 1
        else:
            result[word] = 1

    best_count = 0
    best_word = ""
    for word in result:  
        if result[word] > best_count:
            best_word = word
            best_count = result[word]
        
    return best_word



print(most_common_word("the cat and the dog"))   # the
print(most_common_word("hi hi hi bye"))          # hi
print(most_common_word("one"))                   # one
print(most_common_word("a b b"))   # should be b
print(most_common_word("apple apple zebra"))   # should be apple'''

# Remove duplicates

'''def remove_duplicates(items):
    duplicate = []


    for item in items:
        if item not in duplicate:
            duplicate.append(item)

    return duplicate



print(remove_duplicates([1, 2, 2, 3, 1, 4]))      # [1, 2, 3, 4]
print(remove_duplicates(["a", "b", "a", "a"]))    # ['a', 'b']
print(remove_duplicates([]))                      # []'''

# assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]
# assert remove_duplicates(["a", "b", "a", "a"]) == ["a", "b"]
# assert remove_duplicates([]) == []
# print("all tests passed")

# Combining functions
def count_above_average(numbers):
    def average(numbers):

        total = 0

        for i in numbers:
            total = total + i
    
        if len(numbers) == 0:
            return 0
        mean = total/len(numbers)
        
        return mean