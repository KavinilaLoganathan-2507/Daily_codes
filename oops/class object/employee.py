-- create class called employee with following attributes emp.name , emp id , monthly salary . initialize all attribute with constructor , create object for 3 employee , creAAate method annual income , displa all employee deatils





class Employee:
    def __init__(self, emp_name, emp_id, monthly_salary):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.monthly_salary = monthly_salary

  
    def Annual_income(self):
        return self.monthly_salary * 12

    def Display_details(self):
        print(f"Employee ID: {self.emp_id}")
        print(f"Name: {self.emp_name}")
        print(f"Monthly Salary: {self.monthly_salary}")
        print(f"Annual Income: {self.Annual_income()}")
        print("-" * 25)

emp1 = Employee("Alice", 101, 45000)
emp2 = Employee("Bob", 102, 55000)
emp3 = Employee("Charlie", 103, 60000)

emp1.Display_details()
emp2.Display_details()
emp3.Display_details()

emp1.Annual_income()
