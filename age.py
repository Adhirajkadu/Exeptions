try :
    age=int(input("Enter an age :"))
    print("Entered num is",age)
    if age%2 == 0:
        print("The age is even")
    else:
        print("The age is odd")

except ValueError as ex:
    print("Exception :",ex)

