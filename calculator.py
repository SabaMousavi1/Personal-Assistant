
def Calculator () :
    while True :
     try :
      First_number = int(input("enter your first number : "))
      second_number = int(input("enter your second number : "))
     except ValueError :
        print ('plese enter numbers :  ')
        continue
     while True :
       operation = input ("which operation ? (*,%,+,-) : ")
       if operation == '+' :
         return(First_number + second_number)
       elif operation == '-' : 
         return(First_number - second_number)
       elif operation == '*' :
         return(First_number * second_number)
       elif operation == '%' :
         return(First_number % second_number)
       else :
         print ("please enter just *,-,+ or % ! ")
         continue    