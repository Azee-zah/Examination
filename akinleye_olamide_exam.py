# #QUESTION ONE
# #Defining the functions for the operations


# def add(x, y):
#     return x + y

# def subtract(x, y):
#     return x - y


# def multiply(x, y):
#     return x * y

# def divide(x, y):
#     if y == 0:
#         print("Error: Cannot divide by zero")
#     return x / y



# while True:

#     print("\nArithmetic Operations: ")
#     print("0. exit")
#     print("1. Addition")
#     print("2. Subtraction")
#     print("3. Multiplication")
#     print("4. Division")

#     while True:
#         option = int(input("Enter your options 0-4 here: "))

#         if option == 0:
#                 print("Exiting the calculator")
#                 break
        
#         try:
#             num1 = float(input("Input first number: "))
#             num2 = float(input("Write the second number: "))

#             if option == 1:
#                 print("Result:" , add(num1, num2))

#             elif option == 2:
#                 print("Result: ", subtract(num1, num2))

#             elif option == 3:
#                 print("Result: ", multiply(num1, num2))

#             elif option == 4:
#                 print("Result: ", divide(num1, num2))

#             else:
#                 print("Invalid option, choose the right options")

#         except ValueError:
#             print("Error!")





# # QUESTION TWO
#     while True:
#         user_input = input("Enter a number (or type 'exit' to quit): ")
#         if user_input == "exit":
#             print("Goodbye!")
#             break       # break out of loop
    
#         num = int(user_input)   # convert to integer
    
#         if num % 2 == 0:
#             print("The number is even")
#         else:
#             print("The number is odd")
            



#QUESTION THREE
while True:
        try:
            age = input("Enter your age (or type exit to quit): ")
            if age == "exit":
                print("Goodbye!")
                break
    
            elif (age >= "18"): 
                print("You can vote")
            else:
                print("You cannot vote")
        except:
            print("Invalid input")