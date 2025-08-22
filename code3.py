# Beginner: Using a simple for loop
data = [2, 4,6,8, 10]

even_sum = 0
for num in data:
    if num % 2 == 0:
        even_sum += num

print("Sum of even numbers:", even_sum)
