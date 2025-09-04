# Question 1
# This is a program that allow the user  to perform operations

# function to add a number to another
def add(a, b):
    return a + b
# function to substact a number from the other
def substract(a, b):
    return a - b
# function to multiply a number with the other
def multiply(a, b):
    return a * b
# fuction to divide a number with the other
def divide(a, b):
    if b !=0:
        print("Error")
    else:
        return a / b

# choose option from the following 
print("1. add")
print("2. substract")
print("3. divide")
print("0. exist")


# to input values and functions
while True:
    # chose the following option to perform operations
    choice= input("enter your choose optioon (1/2/3/4/0)") 
    

    if choice =="1":
        num1=float(input("enter your first number:"))
        num2=float(input("enter your second number:"))
        print(f"Result, {add(num1,num2)}")
    elif choice =="2":
        num1= float(input("enter your first number:"))    
        num2= float(input ("enter your second number:"))
        print(f"Result:, {substract(num1,num2)}")
    elif choice =="3":
        num1= float(input("enter your first number:"))    
        num2= float(input("enter your second number:"))
        print(f"result, {divide(num1, num2)}") 
    elif choice == "0":
        print(f"result:, thank you.")   
        break


# question 2
while True:      
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Goodbye!")
        break       # break out of loop
    
    num = int(user_input)   # convert to integer
    
    if num % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")


 # question 3
    while True:

        age = input("Enter your age (or type exit to quit): ")
        if age == exit:
            print("Goodbye!")
            break
        
        try:
            if age >= 18:
                print("You can vote")
            else:
                print("You cannot vote")
        except:
            print("Invalid input")
