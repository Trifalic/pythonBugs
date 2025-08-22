# #Bug code number one..
# #What does this code do:This finds the biggest number in the list

# #? map(function, iterable(s))
# #? mylist = list(dict.fromkeys(mylist))

# def find_max(numbers):
#     biggest = []
#     finalBiggest = [] #Final empty array
#     max_num = 0
#     i = len(numbers) - 1
#     for num in numbers:
#         if num > numbers[i]:
#             biggest.append(num)
#         else:
#             biggest.append(numbers[i])
#         i -= 1
    
#     last = list(dict.fromkeys(biggest))
    
#     j = len(last) - 1
    
#     for num in last:
#         if num > last[j]:
#             finalBiggest.append(num)
#             return finalBiggest
#         else:
#             finalBiggest.append(last[j])
#             return finalBiggest
#         j -= 1
#     # return biggest
        
# # def find_max(numbers):
# #     return numbers > 0
    
# data = [-5, -10, -3, -8]
# # print("Maximum number is:", list(filter(find_max,data)))
# print("Maximum number is:", find_max(data))


#!Final fixed code ..
def find_max(numbers):
    if not numbers:
        return None  # No numbers, no max
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

data = [-5, -10, -3, -8]
print("Maximum number is:", find_max(data))
