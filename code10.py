# Buggy Python Code 😏
def divide_numbers(a, b):
    try:
        return a / b
    except ZeroDivisionError as e:
        print(e)
        return "Cant divide by 0"
    
def process_list(numbers):
    squared = []
    for i in range(len(numbers)):
        squared.append(numbers[i] ** 2)
    return squared

def main():
    nums = [2, 4, 6, 8]
    print("Squared List:", process_list(nums))
    print("Division:", divide_numbers(10,0))

if __name__ == "__main__":
    main()


# Correct Output:
# Squared List: [4, 16, 36, 64]