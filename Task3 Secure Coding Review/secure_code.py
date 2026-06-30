stored_username = "admin"
stored_password = "admin123"

username = input("Enter username: ")
password = input("Enter password: ")

if username == stored_username and password == stored_password:
    print("Login Successful!")
else:
    print("Invalid username or password.")

expression = input("Enter a mathematical expression (Example: 2+3): ")

allowed_characters = "0123456789+-*/(). "

if all(char in allowed_characters for char in expression):
    try:
        result = eval(expression)
        print("Result:", result)
    except Exception:
        print("Invalid mathematical expression.")
else:
    print("Invalid input! Only numbers and + - * / ( ) are allowed.")