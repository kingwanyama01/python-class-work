# This is the concept of Classes and Objects
# A class is a blueprint of an object

# These are classes
class Student:
    def __init__(self, name, age, adm_no, marks):
        self.name = name
        self.age = age
        self.adm_no = adm_no
        self.marks = marks

class User:
    def __init__(self, name, email, password, referral_emails):
        self.name = name
        self.email = email
        self.password = password
        self.referral_emails = referral_emails

    def register(self):
        print("Yes, I can register")

    def login(self):
        print("Yes, I can login")


# These are objects
first_student = Student("Wanyama","100","ADM1","98")
second_student = Student("Willis","101","ADM2","99")

first_user = User("Cynthia","cynthia@test.com","Cynthia@123",["a","b","c"])
second_user = User("James","james@tesme.com","James@123#",["p","q","r"])

# This is how you use classes and objects
print(second_student.age)
print(first_user.email)

first_user.login()
