def add(num1,num2):
    return num1 + num2


pi = 3.14


def my_dec(func):
    def wrapper(*args):
        print("The function started execution...")
        result = func(args)
        print("The function ended !!")
        return func()
    return wrapper

























