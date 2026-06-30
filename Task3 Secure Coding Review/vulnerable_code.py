# vulnerable_code.py

password = "admin123"

username = input("Enter username: ")

user_input = input("Enter a mathematical expression: ")

result = eval(user_input)

print("Result:", result)

if username == "admin" and password == "admin123":
    print("Login Successful!")
else:
    print("Login Failed!")