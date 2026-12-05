
# Task 2: Constructors

class Student:

    # Constructor
    def __init__(self, name, roll_no, course):
        self.name = name
        self.roll_no = roll_no
        self.course = course

    # Display method
    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Course:", self.course)
        print("-------------------")


# Creating objects with different values
student1 = Student("Aditya", 101, "CSE")

student2 = Student("Rahul", 102, "CSE")


# Display student information
print("Student 1 Details:")
student1.display()

print("Student 2 Details:")
student2.display()
