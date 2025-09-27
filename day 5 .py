#take a username and password from the user and store it in a dictionary
#user and password
#store some userid and passwords
#when the user enters the pad if the username doesnot exist in the dict. 
# ask the user to signup...else print the message that user exist


user_id ={"7569665337":"Manik12","123456789":"manoj123","9876453":"bittu134"}
print(user_id)
search=("enter the user id")
search=("enter the password")
if(user_id.get("search")==None):
    print("user doesnot exist in the data")
else:
    print("user exist")


        

