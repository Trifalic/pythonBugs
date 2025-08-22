def find_max(numbers):
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

def main():
    nums = [51, 100, -3, -1]
    print("Maximum Number:", find_max(nums))

if __name__ == "__main__":
    main()
