from functools import reduce

numbers = [10, 20, 30, 40, 50]

def calculate_average(nums):
    gettotal = lambda x, y: x + y  
    total = reduce(gettotal, nums)  
    print(f"The sum of all numbers is {total}")

    return total / (len(nums))

avg = calculate_average(numbers)
print("Average:", avg)
