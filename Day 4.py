print("this is day 4 of python programing")

#16 chek you are eligible for driving license

age = int(input("Enter your age we chek you are eligible for driving license"))

if age <= 18:
    print("you are not eligible for driving license")
else:
    print("you are eligible for driving license")

#17 chek whether a student is eligible for an exam(attendance >75% and fees paid)

print("now we chek you are eligible for Exam")

attendance = int(input("how much you have attendance in the semistar ?"))
fees = str(input("are you pay your fees(y/n)"))

if attendance <= 75 or fees == "n":
    print("you are not eligible for Exam")
elif attendance >= 75 or fees == "y":
    print("you are eligible for Exam")
else:
    print("Enter a valide value")

#18. check whether a customer is eligible for free delivery(order amount > 500 or primum member .)

customers = [
    {
        "id":1,
        "name":"Rudra",
        "order_amount":899,
        "premium":True

    },
    {
        "id":2,
        "name":"Rudra",
        "order_amount":499,
        "premium":False
    }
]

customers_id = int(input("Enter you customar id"))

found = False

for customar in customers:
    if customar["id"] == customers_id:
        found = True

        print("user name =",customar["name"])
        print("user order_amount =",customar["order_amount"])
        print("premium membership =",customar["premium"])

        if customar["order_amount"] > 500 or customar["premium"]:
            print("eligible for free Delivery")
        else:
            print("not eligible for free Delivery")
    break

if not found:
    print("customar not found enter valide id")

#19. check whether a user can log in using the correct username and password
 
users = [
    {
        "id":1,
        "username":"Rudra",
        "password":"Rudra123"
        
    },
    {
        "id":2,
        "username":"kanudo",
        "password":"kanudo123"   
    }
]

username = str(input("Enter your user name"))
password = str(input("Enter your password"))

found = False

for user in users:
    if user["username"] == username and user["password"] == password :
        print("login succfuliy")
        found = True 
        break

if not found :
    print("login fail")


#20. check whether a person is eligible for a senior citizen discount

age = int(input("enter yor age so we can chek you are Eligible for senior citizen discount"))

if age > 56 :
    print("you are Eligible for senior citizen discount")
elif age <56:
    print("you are not Eligible for senior citizen discount")
else:
    print("Enter a valide value")