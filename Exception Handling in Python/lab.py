"""1. Create a program to divide two numbers and handle divide-by-zero errors."""

# a = int(input(" Enter the Number : "))
# b = int(input(" Enter the second Number : "))

# try: 
#     c = a / b
#     print(c)

# except ZeroDivisionError as e :
#     print(e)


"""2. Write a program to accept integer input from the user and handle invalid datatype errors."""

# try:
#     num = int(input("Eneter An Integer : "))
#     print("Entered : ", num)
# except ValueError:
#     print("Error : Invalid input. Please enter an integer")

 

"""3. Create a calculator using exception handling for addition, subtraction, multiplication, and division."""

# a = int(input("enter first number:"))
# b = int(input("enter second number:"))
# operator = input("enter operator (+, -, *, /):")
# try:
#     if operator == "+":
#         print("result:",a+b)
#     elif operator == "-":
#         print("result:",a-b)
#     elif operator == "*":
#         print("result:",a*b)
#     elif operator == "/":
#         print("result:",a/b)
#     else:
#         raise ValueError("Invalid operator...please enter one of +, -, *, /")
# except ValueError as e:
#     print(e)
# except ZeroDivisionError as e:
#     print(e)


"""4. Write a program to calculate student average marks and handle invalid mark entries."""

# try:
#     marks = []    
#     for i in range(5):
#         mark = int(input(f"enter mark for subject {i+1}:"))   
#         if mark < 0 or mark > 100:
#             raise ValueError("Invalid mark...please enter a value between 0 and 100.")
#         marks.append(mark)
#     average = sum(marks)/len(marks)
#     print("average marks:",average)   
# except ValueError as e:
#     print(e)


"""5. Create an ATM withdrawal system with balance validation and exception handling."""

# balance = 1000
# try:  
#     amount = int(input("enter withdrawal amount:"))
#     if amount > balance:
#         raise ValueError("Insufficient balance...please enter an amount less than or equal to your balance.")
#     balance -= amount     
#     print("withdrawal successful...remaining balance:",balance)
# except ValueError as e:
#     print(e)


"""6. Write a login validation program where username and password cannot be empty."""




"""7. Create a program to check whether a file exists before opening it."""




"""8. Write a program to read a file and handle FileNotFoundError."""




"""9. Create a program that accesses list elements and handles IndexError."""




"""10. Write a program that accesses dictionary values and handles KeyError."""





"""11. Create a shopping cart system that validates quantity and price inputs."""




"""12. Write a salary calculation program that prevents negative salary values."""




"""13. Create a program that converts string input into integer using exception handling."""




"""14. Write a program to validate age for voting eligibility."""




"""15. Create a mobile number validation program using raise."""





"""16. Write a password validation system with minimum length checking."""




"""17. Create a simple banking deposit and withdrawal system."""
   



"""18. Write a program to validate employee ID input."""





"""19. Create a program to calculate EMI and handle invalid values."""
  


  
"""20. Write a program to validate email format using exception handling."""




"""21. Create a ticket booking system with seat availability checking."""




"""22. Write a food delivery time calculator using distance and speed."""





"""23. Create a hospital patient registration validation program."""





"""24. Write a program to validate product stock availability."""




"""25. Create a marksheet generator with subject validation."""




"""26. Write a program to calculate electricity bill with proper validations."""




"""27. Create a fuel consumption calculator with exception handling."""




"""28. Write a program to validate online payment amount."""





"""29. Create a train reservation system using exception handling."""





"""30. Write a program to validate Aadhaar number length."""










