data = [2, 4, 6, 8, 10]

even_sum = 0  # start from zero like your coding ego
for num in data:
    if num % 2 == 0:   # check if even
        even_sum += num  # add it manually

print("Sum of even numbers:", even_sum)
