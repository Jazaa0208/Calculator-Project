print("===================================")
print(" Welcome to the Calculator Program ")
print("===================================")
user1 = int(input("Enter your Number 1: "))
print("Please select the below operations to perform\n"
      "1. Addition (+)\n"
      "2. Substraction (-)\n"
      "3. Multiplication (*)\n"
      "4. Division (/)\n"
      "5. Modulus (%)\n"
      "6. Floor Division (//)")
operation = input("Choose the option : ")
user2 = int(input("Enter your Number 2: "))
result = 0
if operation =='+':
    result = user1+user2
elif operation =='-':
    result = user1-user2
elif operation =='*':
    result = user1*user2
elif operation =='/':
    if user2 !=0:
        result = user1/user2
    else :
        print("Cannot divide by zero")
elif operation =='%':
    result = user1%user2
elif operation =='//':
    result = user1//user2
else :
    print("Invalid Operation")
    exit()
#exit() immediately stops the execution of the program.
print(f"Result Of {user1} {operation} {user2} = {result}")

