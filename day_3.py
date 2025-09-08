"""Write a Python program that takes a character as input and checks whether
it is a vowel or not. Use the
if-else statement."""

# letter=input("enter a letter:")
# vowels=['a','e','i','o','u','A','E','I','O','U']
# if letter in vowels:
#     print("it is vowel")
# else:
#     print("it is a consonant")    


"""2. Age Group Classification
Write a program that takes an age as input and classifies the person into
one of the following age groups:
Child: 0-12 years
Teenager: 13-17 years
Adult: 18-64 years
Senior: 65 years and older"""


# age=int(input("enter the age of the person:"))
# if age<=12:
#     print(f"you are a child and your age is{age}")
# elif age<=17:
#     print(f"you are a teenager and your age is{age} ")  
# elif age<=64:
#     print(f"you are a adult person and your age is{age}")   
# elif age<=65:
#     print(f"you are a old person and your age is{age}") 
# else:
#     print("entered invalid number")          

"""Number Classifier:
Write a program that takes an integer as input and classifies it as positive,
negative, or zero. Use the
if-elif-else statement."""

# num_1= int (input ("enter a number"))
# possitive=[1,2,3,4,5,6,7,8,9,10]
# negative=[-1,-2,-3,-4,-5,-6,-7,-8,-9,-10]
# if num_1 in possitive:
#     print(f"{num_1}is a posstive number ")
# elif num_1 in negative:
#     print(f"{num_1} is a negative number")
# else:
#     print(f"{num_1} is zero")    


"""Leap Year Checker:
Create a program that checks whether a given year is a leap year or not. A
leap year is divisible by 4, but not by 100 unless it is divisible by 400."""
# year=int(input("enter the year:"))
# if (year % 4==0 and year % 100 !=0 or year % 400==0) :
#     print(f"{year} is leap year")
# else:
#     print(f"{year} is not aleap year")
# """
"""Calculator:
Build a simple calculator program that takes two numbers and an operator
(+, -, *, /) as input and performs the corresponding operation    """


# num_1=int(input("enter  first number:"))
# num_2=int(input("enter the second number:"))
# operator=input("enter an operator:")
# if operator== "+":
#     print(f"adding of first and second number you got{num_1 + num_2}")
# elif operator=="-":
#     print(f" subtracting of first and second numbers you got {num_1-num_2}")

# elif operator=="*":
#     print(f"multiplying of first and second number you got{num_1* num_2}")
# elif operator=="/":
#     print(f"dividing of first and second number you got {num_1/num_2}")  

"""6. Short Hand If:
Rewrite the following code using the short-hand
if statement:
Quiz Questions: 3
x = 8
if x % 2 == 0: result = "Even"
else: result = "Odd"""

# x=8
# print(f"{x} is even") if x% 2==0 else print(f"{x} is odd")

"""Discount Calculator:
Create a program that calculates the final price after applying a discount.
The program should take the original price and the discount percentage as
input.
"""

# product_cost=20000
# discount=int(input("enter the disscount percentage"))
# final_cost=product_cost*(discount/100)
# after_discount=product_cost-final_cost
# print(f"The product cost is {product_cost} RS and they give {discount}% discount then finally the product_cost is {after_discount}RS")

"""BMI Calculator:
Write a program that calculates the Body Mass Index (BMI) using the
formula: BMI = weight (kg) / (height (m))^2. The program should take
weight and height as input."""

# weight=int(input("enter the body weight in kg:"))
# height=int(input("enter the body height in meteres:"))
# bmi=weight/height ** 2
# print(f"your bmi is{bmi}")