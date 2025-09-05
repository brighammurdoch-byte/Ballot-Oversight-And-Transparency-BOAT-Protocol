class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase_salary(self, increase):
        self.salary = self.salary*(1+(increase/100))

john = Employee("John", 5000)
john.increase_salary(10)
print(john.salary)