# Program: Count number of vowels in a string

text = "Hello World"

def count_vowels(s):
    vowels = "aeiou"
    count = 0
    for char in s.lower():  # Convert to lowercase
        if char in vowels:
            count += 1
    return count

print("Number of vowels:", count_vowels(text))
