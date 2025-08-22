# Program: Reverse a list using a loop

numbers = [1, 2, 3, 4, 5]

def reverse_list(nums):
    reversed_nums = []
    i = len(nums) - 1
    while i >= 0:
        reversed_nums.append(nums[i])
        i -= 1
    return reversed_nums

print(reverse_list(numbers))
