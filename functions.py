# There are two types of functions:
    # i. Inbuilt Functions
print("Hello there in functions")
name = "      James      "
print(name.upper())
print(name.lower())
print(name.strip())

number = 1000
print(number)
print(abs(number))
print(number - -1000)
    # ii. Custom/User defined functions
def my_avg(x, y, z):
    answer = (x + y + z)/3
    return answer

print(my_avg(20,30,40))
print(my_avg(675,534,7567))
print(my_avg(3423,554645,75675))
print(my_avg(34,54,8080))

def simple_interest_calc(p, r, t):
    interest = (p * r * t)/100
    return interest

print(simple_interest_calc(1000,10,5))

def user_login(email,password):
    registered_email = "test@example.com"
    registered_password = "test@123"
    if email == registered_email and password == registered_password:
        return True
    else:
        return False

print(user_login("test@example.com","test@123"))
