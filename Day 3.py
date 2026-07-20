print("Welcome to the Day 3 of python programing")

#if-else & Elif

#11.write a program to assgin grades based on marks.

print("lest's chek your marks...")

marks = float(input("Enter your marks.."))

if marks > 90:
    print("wow you got a A grade")
elif marks > 70:
    print("wow you got a B grade")
elif marks > 60:
    print("you need to improve your study")
elif marks < 50:
    print("your are fail bull shit....")
else:
    print("Enter a number not charter")


#12.write a program to calculate a student's result(pass/fail)
print("are you pass or fail lest chek...")

result = float(input("Enter your percantage..."))

if result < 30:
    print("you are fail")
else:
    print("wow you are pass..")

#13.write a program to chek whether a person is a child,teenager,adult,or senior citizen based on age.
print("now chek your are a chiled , teenager ,adult or senior ")

age = int(input("Enter your age.."))

if age < 12 :
    print("you are a child")
elif age < 19:
    print("you are a teenager")
elif age < 59 :
    print("you are a adult")
else:
    print("you are a senior citizen")

#14. write a program to creae a simple calculator using if-elif-else

calculator = int(input("Enter 1(+) 2(-) 3(*) 4(/) for calcalution..."))

num1=int(input("Enter first number..."))
num2=int(input("Enter secound number..."))

if calculator == 1:
    addition = num1 + num2 
    print("your addition is ",addition)
elif calculator == 2:
    subtraction = num1 - num2
    print("your subtraction is",subtraction)
elif calculator == 3:
    multiplication = num1 * num2
    print("your multiplication is",multiplication)
elif calculator == 4:
    division = num1 / num2
    print("your division is",division)
else:
    print("Enter a valide value....")

#15.write a program to calculate electricity bills based on units consumed.

print("We calculate Electricity bills....")

units = int(input("how much your units consumed:"))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = units * 7
elif units <= 300:
    bill = units * 10
else:
    bill = units * 12

print("your bill is :",bill)

