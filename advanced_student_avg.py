class Student:
    def __init__(self, name, marks=None):
        self.name = name
        self.marks = list(marks) if marks is not None else []

    
    def add_mark(self, mark):
        self.marks.append(mark)
    
    def average(self):
        return sum(self.marks) / len(self.marks)


s1 = Student("Tanishq")
s1.add_mark(90)
s1.add_mark(95)

s2 = Student("Rohan")
s2.add_mark(80)

print("Tanishq Average:", s1.average())  
print("Rohan Average:", s2.average())  

#?Wanted Output
# Tanishq Average: 92.5
# Rohan Average: 80
