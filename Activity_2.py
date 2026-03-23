def cube(number):
    #Calculating the cube of a number
    return number*number*number

def by_three(number):
    if number % 3 == 0:
        return cube(number)
    else:
        return False
print(by_three(15))
print(by_three(10))