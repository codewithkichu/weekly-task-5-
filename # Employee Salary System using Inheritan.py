# Employee Salary System using Inheritance + Polymorphism


class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary



class Manager(Employee):
    def calculate_salary(self):
        bonus = 0.20 * self.base_salary   # 20% bonus
        return self.base_salary + bonus



class Developer(Employee):
    def calculate_salary(self):
        bonus = 0.10 * self.base_salary   # 10% bonus
        return self.base_salary + bonus



class Intern(Employee):
    def calculate_salary(self):
        stipend = 2000   # Fixed stipend added
        return self.base_salary + stipend




print("===== Employee Salary System =====")

manager = Manager("Rahul", 50000)
developer = Developer("Anjali", 40000)
intern = Intern("Vikram", 15000)

employees = [manager, developer, intern]

for emp in employees:
    print("Employee Name:", emp.name)
    print("Base Salary: ₹", emp.base_salary)
    print("Total Salary: ₹", emp.calculate_salary())
    print()