class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks


s1 = Student(101, "ABC", 85)
ptr = s1

print("student detail")
print("Roll No:", ptr.roll_no)
print("Name:", ptr.name)
print("Marks:", ptr.marks)