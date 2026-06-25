try:
    number = int(input("Please enter a number: "))
    print("The number you entered is:", number)
except ValueError as ex:
    print("Exception occurred:", ex)