# Buggy Student Marks Program

class Student:
    def __init__(self, name, marks):
        self._name = name 
        self._marks = marks    

    def average(self):
        return sum(self._marks) / len(self._marks)   
    def __str__(self):
        return f"Student:{self._name}, Avg Marks:{self.average()}"

# Object banate hai
s1 = Student("Tanishq", [80, 90, 75])
print(s1)

#Right output Student: Tanishq, Avg Marks: 81.67