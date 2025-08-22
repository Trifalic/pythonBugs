from functools import reduce
# Program: Calculates the average of numbers in a list

#! avg = sum of all numbers  / total amount of the numbers

numbers = [10, 20, 30, 40, 50]

def calculate_average(nums):
    gettotal = lambda x,y: x+y
    total = reduce(gettotal,nums) 
    print(f"The sum of the all numbers is {total}")
        
    return total / len(nums)

avg = calculate_average(numbers)
print("Average:", avg)