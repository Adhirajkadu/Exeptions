while True:
    try :
        num1,num2=eval(input("Enter two numbers, seperated by comma :"))
        result=num1/num2
        print("Result is :",result)

    except ZeroDivisionError:
        print("Division by zero is not possible")
    
    except NameError as ex:
        print("Exeption :",ex)

    except SyntaxError:
        print("Comma is missing. Enter like this 1,2.")

    except:
        print("Wrong input")

    else:
        print("No exeptions")
    
    finally:
        print("I will run no matter what")