class Authenticate:
    def __init__(self, username, email,password):
        self.username = username
        self.email = email
        self.password = password

    def register(self):
        print(f"I can register with {self.email} and {self.password}")

    def login(self):
        print(f"I can login with either {self.username} or {self.email}")

    def logout(self):
        print("logout successful")

class Teacher(Authenticate):
    def __init__(self, username, email, password, age):
        super().__init__(username, email, password)
        self.age = age



teacher_one = Teacher("Wanyama","wanyama@test.com","wanyama@123","100")
teacher_one.register()