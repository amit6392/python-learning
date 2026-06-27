import sys
def addition(num1,num2):
    add= num1+ num2
    return(add)

def subtraction(num1,num2):
    sub = num1-num2
    return(sub)

#num1=sys.argv[1] #by default python takes all as strings, so if we pass like this it will concatenate eg 2,3 = 23 and not add it 
num1=int(sys.argv[1])
operation=int(sys.argv[2])
num2=int(sys.argv[3])

if operation == "add":
    output = addition(num1,num2)
    print(output)

