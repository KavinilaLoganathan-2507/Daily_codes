class Student:
    def __init__(self, name, marks):
        # Private attributes (using double underscore __)
        self.__name = name
        self.__marks = marks

    # Getter method to safely read private data
    def get_details(self):
        print(f"Student Name: {self.__name}")
        print(f"Marks: {self.__marks}")

    # Setter method to safely update private data with validation
    def set_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
            print("Marks updated successfully.")
        else:
            print("Invalid marks! Please enter a value between 0 and 100.")


# Taking user input outside the class
name_input = input("Enter a name: ")
marks_input = int(input("Enter marks: "))

# Creating an object
s1 = Student(name_input, marks_input)

# Accessing data through methods
s1.get_details()


s1.set_marks(95)
s1.get_details()
