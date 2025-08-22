# Program: Calculate average age from a list of people
# BUG: The people array[2]

people = [
    {"name": "Tanishq", "age": 14},
    {"name": "Alex", "age": 20},
    {"name": "Sam"}  
]

def average_age(lst):
    total = 0
    for person in lst:
        total += person["age"]
    return total / len(lst)

print("Average age:", average_age(people))
