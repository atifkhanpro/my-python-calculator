num1 = int(input("enter your number "))
num2 = int(input("Enetr 2nd number "))
operator = (input("Enter your operator "))

def calculator (num1 , num2 , operator):
    if operator=='+':
        return(num1+num2)
    elif operator=="-":
        return(num1 - num2)
    elif operator=="*":
        return(num1*num2)
    elif operator=="/":
        return(num1/num2)
    else :
        return("program error ") 
result = calculator(num1 , num2 , operator)
print(result)