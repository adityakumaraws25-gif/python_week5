
# Task 1: Classes and Objects

# Creating a Student class
class Student:

    # Method to display student information
    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Course:", self.course)
        print("----------------------")

# Creating the first object
student1 = Student()

student1.name = "Aditya"
student1.roll_no = 101
student1.course = "CSE"

# Creating the second object
student2 = Student()

student2.name = "Rahul"
student2.roll_no = 102
student2.course = "CSE"

# Displaying student information
print("Student 1 Details:")
student1.display()

print("Student 2 Details:")
student2.display()