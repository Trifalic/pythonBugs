from functools import reduce
#Code which do the sum of the even numbers 
#The code have some bugs

def sum_even_numbers(x,y):
    if x % 2 == 0 and y % 2 == 0:
       return x + y
    else:
        return x + 0

data = [2, 4, 6, 8, 10]
print("Sum of even numbers:", reduce(sum_even_numbers,data))

data2 = [2, 4, 5, 6, 8, 10]

evenSum = reduce(sum_even_numbers,data2)
print(f"The sum of the even numbers is {evenSum}")
