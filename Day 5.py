print("Wellcome to day 5 of python Nested if")

#1. write a program to determine the largest of three numbers useing nested if.

num1 = int(input("Enter a number 1...?"))
num2 = int(input("Enter a number 2...?"))
num3 = int(input("Enter a number 3"))

if num1 >= num2:
    if num1 >= num3:
        largest = num1
    else:
        largest = num3
else:
    if num2 >= num3:
        largest = num2
    else:
        largest = num3


print("this number is largest numebr",largest)
        
#2. write a program to check admission eligibility based on marks and interview result.

marks = int(input("how much mark you got in Exam..?"))
interview = input("you are pass in interview...?(y/n)")

if marks >= 75:
    if interview == "y":
       print("You are eligibile for the admission...")
    else:
        print("you are not pass on the interview..pass the interview")
else:
    print("you have not good mark in the Exam the base mark is 75+...soorryyy")
        
#3.Write a program to determine loan eligibility based on salary and credit score.

salary = int(input("what is your salary...?"))

creditscore = int(input("what is your credit score..?"))

if salary >= 20000:
    if creditscore >= 10000:
        print("you are eligibile for the loan")
    else:
        print("Your creditescore is low...that's why you are no eligibile")
else:
    print("Your salary are not more the 20000 that's why you are not eligibile")


#4. write a program to check whether a student qualifies for a scholarship base on marks and family income.

Exammarks = int(input("what is your Exam marks...?"))
familyincome = int(input("what is yor family income...?"))

if Exammarks >= 50:
    if familyincome <= 120000:
        print("you are qualifies for the scholarship")
    else:
        print("your family income are more then 120000 so you are not qualifies for the scholarship")
else:
    print("ohh you got less ten 50 mark so you not got a scholarship")

