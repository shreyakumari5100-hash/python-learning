# # email=input("enter you email")
# # password=input("enter your password")

# # if email == "shreyaKumari5100@gmail.com" and password == "26112005":
# #     print("welcome to the login profile page")
# # elif email == "shreyakumari5100@gmail.com" and password != "26112005":
# #     print("enterd wrong password")
# #     password = input("enter you password again")
# #     if password == "26112005" :
# #      print("entered the right password")
# #     else:
# #      print("left with 2 more attempts")
# # else:
# #     print("error try again")

# email=input("enter you registered email:")
# if '@' in email:
#     pass
# else:
#     print("entered the wrong email")

email=input("enter your registered email:")
password=input("enter your registered password:")

if "@" in email:
    if email=="shreyakumari5100@gmail.com" and password=="26112005":
        print("welcome to the login page")
    elif email=="shreyakumari5100@gmail.com" and password != "26112005":
            print("check your password")
            password=input("enter your password again")
            if password == "26112005":
                print("welcome")
            else:
                print("2 attempts left")
    else:
        print("error try again")
else:
    print("enterd the wrong email")
