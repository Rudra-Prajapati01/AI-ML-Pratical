print("Welcome to the day 2 of python ")

#1. Chek the whether a number is positive,negative,or zero

print("we chek the number positive or nagative ya zero")

num = float(input("Enter the number...."))
if num < 0:
    print("The number is nagative...")
elif num > 0:
    print("The number is positive...")
else:
    print("The number the zero")


#2.Chek the number is odd or even

print("we chek the number odd or even")

num = float(input("Enter the number...."))

if num % 2 == 0 :
    print("the number is odd")
else:
    print("the number is even")
    
#3.chek whether a person is eligible for voting.

print("we che a person is eligible for voting")

age = float(input("Enter your age...?"))

if age > 18:
    print("you are eligible for voting")
else:
    print("you are not eligible for voting")

#4. find the larger of two numbers.

print("Find the larger of two numbers")

num1 = float(input("Enter the number number one"))
num2 = float(input("Enter the number number two"))

if num1 < num2 :
    print("The number 2 is larger")
else:
    print("The number 1 is larger")

#5. find the largest of three number

print("Now we find")

number1 = int(input("Enter the first number"))
number2 = int(input("Enter the secound number"))
number3 = int(input("Enter the theird number"))

if (number1 > number2) and (number1 > number3):
    largest = number1
elif(number2 > number1) and (number2 > number3):
    largest = number2
else:
    largest = number3

print("this number is largest number ",largest)

#6.Chek whether a year is leap year.

year = int(input("Enter a year:"))

if(year % 400 == 0) or (year % 4 == 0 and year %100 != 0):
    print("leep year")
else:
    print("not a leep year")

#7. chek the whether a character is vowel or a consonant

print("Chek the vowel or a consonant")

ch = input("Enter the character...Plzz Enter only one character")


if ch == 'a' or  ch == 'e' or  ch == 'i' or  ch == 'o' or  ch == 'u' or  ch == 'A' or  ch == 'E' or  ch == 'I' or  ch == 'O' or  ch == 'U':
    print("this is vowel ch")
else:
    print("this is consonant")

#8. chek the number is divisible by both 5 and 11.

print("now we chek the number is divisible by both 5 and 11")

divisible = float(input("Enter the number..."))

if divisible  % 5 == 0 and divisible % 11 == 0:
    print("this divisible by both 5 and 11")
else:
    print("This number are not divisible by both")

#9. check whether a number is divisible by 3 or 5.

print("Now we chek the a number is divisible by 3 or 5")

numb = int(input("Enther the number....."))

if (numb % 3  == 0) or (numb %5  == 0):
    print("this number is divisible by 3 or 5")
else:
    print("this number is not divisible 3 or 5")

#10. chek whether a number is a multiple of 7.
print("chek whether a number is a multiple of 7")

numbe = int(input("enter a number:"))

if numbe % 7 == 0:
    print("the number is multiple of 7.")
else:
    print("the number is not a multiple of 7.")


