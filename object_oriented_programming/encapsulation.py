class Employee:
    def __init__(self, name, age, hiv_status):
        self.name = name
        self.age = age
        self.__hiv_status = hiv_status

    def get_hiv_status(self):
        return self.__hiv_status

employee_one = Employee("Jane Doe","100","Negative")
print(employee_one.name)
# print(employee_one.__hiv_status) this will throw an exception

print(employee_one.get_hiv_status())