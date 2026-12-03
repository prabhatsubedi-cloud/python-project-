atm_user_id = 10 
atm_user_pin = 5665 

inputid = int(input("Enter user id "))
inputpin = int(input("Enter pin"))

if atm_user_id == inputid or atm_user_pin == inputpin:
    print("Login Successfull")
else:
    print("Login Failed")