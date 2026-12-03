#try:
    #num1 = float(input("Enter num1 : "))
    #num2 = float(input("Enter num2 :"))

    #sum = num1 + num2
    #print(f"The sum is {sum}")

#except:
 #   print("Please enter only number")

#finally:
 #   print("Program completed finally")


#try:
   # result = 10 / 0
#except ZeroDivisionError:
 #   print("Error: Cannot divide by zero")

try:
    value = int(input("Enter a number: " ))
    result = 10 / value
    print(result)

except ValueError:
    print("Error: Invalid input")

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

finally:
    print("Program completed successfully")
        



