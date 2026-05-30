# python program to create calcultor.

# 3 steps to build calculator program
#   1. function for operations
#   2. user input
#   3. print result

#function to add two no.
def add(num1,num2):
    return num1 + num2

#function to subtract two no.
def subtract(num1,num2):
    return num1 - num2

#function to multiply two no.
def multiply(num1,num2):
    return num1 * num2

#function to divide two no.
def divide(num1,num2):
    return num1 / num2

#function to average two no.
def avg(num1,num2):
    return (num1 + num2)/2


print("please select a operations:\n" 
      "1. Addition\n"\
      "2. Substraction\n"\
      "3. Multiplication\n"\
      "4. Division\n"\
      "5. Average\n" )

select = int(input("Select a operations from 1,2,3,4,5: "))

number1 = int(input("Enter the first number:"))
number2 = int(input("Enter the second number:"))

if select == 1:
    print(number1, "+", number2, "= ", add(number2,number1))

elif select == 2:
    print(number1, "-", number2, "= ", subtract(number2,number1))

elif select == 3:
    print(number1, "*", number2, "= ", multiply(number2,number1))

elif select == 4:
    print(number1, "/", number2, "= ", divide(number2,number1))

elif select == 2:
    print("(",number1, "+", number2,")","/","2", "= ", avg(number2,number1))

else:
    print("Invalid operation! register again: ")