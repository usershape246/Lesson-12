#activity 1:
def well_wishes():
    print("Hello, how are you")

well_wishes()

#activity 2:
weather = input("Write either spring or autumn ")
def spring():
    print("The weather is rain and is 20 degrees celcius")

def autumn():
    print("The weather is nightime and is 14 degrees celcius")

if weather == "Spring" or weather == "spring":
    spring()
elif weather == "Autumn" or weather == "autumn":
    autumn()
else:
    print("Fudge you")

#activity 3:
print()
print("Calculator")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
sign = input("Write the sign for the equation you want: ")

def plus(a,b):
    return a+b
def minus(a,b):
    return a-b
def times(a,b):
    return a*b
def divide(a,b):
    return a/b

if sign == "+":
    print(plus(num1,num2))
elif sign == "-":
    print(minus(num1,num2))
elif sign == "*" or sign == "x":
    print(times(num1,num2))
elif sign == "/":
    print(divide(num1,num2))
