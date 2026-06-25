try:
    num1, num2 = eval(input("Enter two numbers separated by a comma: "))
    result = num1 / num2
    print(f"The result of dividing {num1} by {num2} is: {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Please enter valid numbers.")
except:
    print("An unexpected error occurred.")
else:
    print("The operation was successful.")
finally:
    print("Thank you for using the program.")