try:
    x = 10
    y = 0
    z = x / y
    print(f"The answer is {z}")
except Exception as e:
    print("There was an error", e)

names = ["James","brian","Cynthia","Willis"]
try:
    name = names[3]
except Exception as e:
    print(f"An error occurred {e}")
else:
    print(f"The actual name is {name}")