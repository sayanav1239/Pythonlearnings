# a = 20
# b = 20
# print(a/b)



# a = 20
# b = 0
# print(a/b)              # Exception handling (error , zero devisionerror : division by zero )



# try:
#     age = input(" Enter Your Age : ")
#     print(age + 10)
# except:
#     print("Can only concatinate string to string. We need to convert string to integer type.....")
#     print("age : ",int(age) + 10)



# file = open("testfile.txt",'w')
# file.write("this is a sample test...")



# try:
#     with open("n.txt",'r+') as f:
#         f.read()
# except:
#     print("file not found....")            #file not found




# age = int(input(" Enter Your Age : "))
# try:
#     if age < 0:
#         print(" Age Cannot be negative...")

# except:
#     print(" Age ")




""" Types of Errors """

""" 1. zero division"""

# x = 10
# y = 0

# try:                       # exception varaan chance ulla code 
#     print(x / y)               
# except Exception as e:     # handle cheyyandath
#     print(e)
# else:                                                    # try block work aayaal kodukkunnath
#     print("There is no exception in try block...")       
# finally:                                                 # enthaayaalum run aakkandth
#     print("The block of code that must run...")          




""" 2. value error handling """

# try:
#     x = int(input("Enter a number : "))
#     print(x + 20)

# except Exception as e:
#     print(f"An exception occured, {e}. Please enter a number..")
# else:
#     print("Operation done.")
# finally:
#     print("Execution completed.")




""" 3. name error"""

# a = 10
# b = 20

# try:
#     c = a / b
#     print(d)
# except NameError as n:
#     print(n)



"""4.Type Error"""

# try:
#     result = "20" + 5
# except TypeError as t:
#     print(t)



"""5.Index Error """

# try:
#     x = [2,3,5]
#     x[5] = 50
# except IndexError as i:
#     print(i)



"""6.KeyboardInterupt Error"""

# try:
#     x = input("Press ctrl + c")
#     print(x)
# except KeyboardInterrupt as e:
#     print(e)
# print("...............")


"""----------------------------------------------------------------------"""


# try:
#     x = int(input("Enter number: "))
#     y = int(input("Enter another number: "))
#     print(x / y)
# except ValueError:
#     print("Please enter only numbers: ")
# except ZeroDivisionError:
#     print("Division by zero is not allowed: ")
# except Exception as e:
#     print("An error occured: ")




""" Multiple Exception in One except """

# try:
#     x = int("abc")
# except (ValueError,TypeError) as e:
#     print(" Value or Type error occured ",e)




""" raise in Python Exception handling """     # manually exception trigger cheyyaan  

# syntax : raise ExceptionType("error message") 


#   * raise will stop the programming execution ... 

"""example"""
# age = -5
# if age < 0:
#     raise ValueError("Age cannot be negative")
# print("Valid age")



# num = int(input("Enter a Positive number : "))
# if num <= 0:
#     raise ValueError("Number must be positive")
# print("Square:",num*num)



""" Eligibility for voting """

# age = int(input("Enter Your Age : "))
# if age < 18:
#     raise ValueError("Age must above 18")
# print("Eligible for voting")



""" password and username validation  """

# username = "sayana"
# password = "sayana123"
# u_name = input(" Enter UserName : ")
# u_pass = input(" Enter Password : ")

# if username != u_name and password != u_pass:
#     raise PermissionError("Invalid Password or UserName")
# print(" Valid")



"""  """

# name = input(" Enter your Name : ")
# if name == "":
#     raise ValueError(" Name can't be Empty...")
# print(" Value Inserted")



"""  """

# class sayana_bday(Exception):
#     pass

# s_day = "14"
# s_month = "May"
# day = input(" Enter a Day : ")
# month = input(" Enter a Month : ")

# if s_day == day and s_month == month:
#     raise sayana_bday(" It's Bday Time....")

# print(" Today is not Sayana's Bday....")



""" """

# class MarkError(Exception):
#     pass

# try:
#     marks = int(input(" Enter Your Marks : "))

#     if marks > 100 :
#         raise ValueError(" Marks Cannot Exceed 100 ")
    
# except ValueError as e:
#     print("Error : ", e)

# print("Checking.....")




"""   """

# try:
#     x = int("abc")
# except ValueError:
#     print("Type Conversion Error:")
#     raise                             # exception ullil raise koduthaal ath stop aavum....
# print(".........")






""""  """

# try:
#     x = int("abc")
# except ValueError:
#     raise TypeError("Conversion Failed -- wrong type ")






""""  """

# def withdraw(balance, amount):
#     if amount > balance:
#         raise Exception("Insufficient Balance")
#     return balance - amount

# withdraw(500,1000)






"""   """

# class StockError(Exception):
#     pass
# try:
#     product_stock = int(input("Enter Stock : "))
#     if product_stock < 0:
#         raise StockError("Stock price cannot be negative")
# except StockError as e:
#     print("Error : ", e)
    
# print("Checking stock .....")
    





""" assertion """

# x = 0
# assert x > 0     # AssertionError
  


""" """

# age = -1
# assert age >= 0, "Age cannot be negative"     # assertionerror 



""" """

# def square_root(x):
#     assert x >= 0, "Input Must Be Non-Negative"
#     return x ** 0.5
# print(square_root(-4))                #assertion error



""" """

# try:
#     m_spend = 5000
#     assert m_spend >= 1000, "Minimum Spend must be higher than 1000 "
# except AssertionError as e:
#     print(e)
 
# print("done")



""" """

# item = []
# assert len(item) > 0, "List should not be empty" 

# for i in range(11):
#     assert i < 10
#     print(i)
















































































































































































































