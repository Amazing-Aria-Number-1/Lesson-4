correct_username = "6789"
correct_password = "sup"

username = input("enter the username plz")
password = input("enter password plz")

if username == correct_username and correct_password:
    print("you have succeded in your login quest")
elif username != correct_username:
    print(" ur username is wrong, plz pay $100 to get a new one")
elif password != correct_password:
    print("ur password is wrong plz pay 600000000 dollars for a new one")