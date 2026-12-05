
# Task 3: Inheritance

# Parent class
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Child class
class Student(Person):

    def __init__(self, name, age, roll_no, course):

        # Calling parent constructor
        super().__init__(name, age)

        self.roll_no = roll_no
        self.course = course

    def display_student(self):

        # Inherited method
        self.display_info()

        print("Roll Number:", self.roll_no)
        print("Course:", self.course)


# Creating student objects
student1 = Student("Aditya", 21, 101, "CSE")

student2 = Student("Rahul", 22, 102, "CSE")


# Display information
print("Student 1 Details:")
student1.display_student()

print("\nStudent 2 Details:")
student2.display_student()
