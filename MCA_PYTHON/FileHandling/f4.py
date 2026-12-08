# Base class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_personal_details(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Derived class
class Student(Person):
    def __init__(self, name, age, roll_no, marks):
        # Reuse parent class constructor
        super().__init__(name, age)
        self.roll_no = roll_no
        self.marks = marks

    def show_student_details(self):
        self.show_personal_details()
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)


# Accept student details
name = input("Enter student name: ")
age = int(input("Enter age: "))
roll_no = input("Enter roll number: ")
marks = float(input("Enter marks: "))

# Create Student object
student = Student(name, age, roll_no, marks)

# Display details
print("\nStudent Details:")
student.show_student_details()
