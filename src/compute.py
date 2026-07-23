def add(x, y):
    ''' returns sum of x and y'''
    return x+y

def subtract(x, y):
    ''' return difference of x and y'''
    return x - y

def multiply(x,y):
    ''' returns product of x and y'''
    return x * y

def divide(x, y):
    ''' returns quotient of x when divided by y if y is zero then returns infinity'''
    try:
        return x / y
    except ZeroDivisionError:
        print("Cannot divide by Zero!")
        return float("inf")
    