#String reverser in python

#Taking an string input from the user
string = input("Enter the string to reverse:")
print(f"The string you entered is:{string}")

def reverse_string(userString):
    stringLength = len(userString) - 1
    for i in range(stringLength):
        print(userString[stringLength])
        stringLength -= 1
    print(userString[0])#We have to manually add the index number 0 
    
reversed_string = reverse_string(string)