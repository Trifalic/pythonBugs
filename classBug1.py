class Student:
    def __init__(self, name, age): 
        self.name = name
        self.age = age

    def get_grade(self, marks):
        marks = int(marks)
        if marks >= 90:
            return "A"
        elif marks >= 75:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 50:
            return "D"
        else:
            return "F"

# Bugged part
student1 = Student("Tanishq", int("14"))  # age should be int not str

try:
    print(student1.name, "got grade", student1.get_grade(88))
except TypeError as e:
    print("Error:", e)