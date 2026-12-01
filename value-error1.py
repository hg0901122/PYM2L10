try:
    number = int(input("Enter a number: "))
    print("The bumber enterd is", number)

except ValueError as ex:
    print("Exception:", ex)