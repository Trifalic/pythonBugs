class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = list(marks)  # list of marks
    
    def average(self):
        return sum(self.marks) / len(self.marks)
    

s1 = Student("Tanishq", [85, 90, 95])
print("Average Marks:", s1.average())
# Expected Output: 90