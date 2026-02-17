try :
    num=int(input("Enter a number :"))
    print("Entered num is",num)
except ValueError as ex :
    print("Exeption :",ex)