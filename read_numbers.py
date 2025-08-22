def read_numbers(filename):
    nums = []
    with open(filename, 'r') as file:
        lines = file.readlines()
        
    for n in lines:
        n = n.strip()
        if n:
            nums.append(int(n))
    return nums

def average(nums):
    return sum(nums) / len(nums)

data = read_numbers("numbers.txt")
print("Average:", average(data))