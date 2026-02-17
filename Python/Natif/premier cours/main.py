import random

#print("toto") #this is the comment

# first_variable = 10
# float_variable = 5.5
# name = "toto"
# is_valid = True

# class Person:
#     def __init__(self, _name, _age): #__init__(self): signature d'un constructeur par défaut suivi de pass
#         self.name = _name #variable menbre
#         self.age = _age

#     def hello(self):
#         self.machin = 2.2


# first_person = Person("Thibo", 15)
# print(first_person.name)

# def greets_test(_name): #signature de fonction
#     return f"Hello {_name}" #f = equivalent du $ c#


# print(greets_test("Alice"))

# def return_float(float_value):
#     return float_value + 1.5 #pas besoin de detaillé de type de retour, il l'interprete tout seul

# print(return_float(0))

# name = input("Input your name here :") #Console.ReadLine de python
# print (f"Hello user {name}")

#Exo1
# def first_message(_text):
#     return f"Hello {_text} World"

# print (first_message("Python"))

#Exo2
# name = input ("input your name here :")
# age = int(input ("input your age here :"))
# print (f"hello {name} {age} years old")

#Exo 3
# _first_number = int (input("give me first number :"))
# _second_number = int (input("give me second number :"))
# print (_first_number + _second_number)

#Exo 4
# _number = int (input ("enter a number :"))
# if _number % 2 == 0
#     print('even')
# else:
#     print ('odd')
#print ("Even" if _number % 2 == 0 else "Odd")


#exo 5
# _nmb1 = int(input ("enter first number :"))
# _nmb2 = int(input ("enter second number :"))
# _nmb3 = int(input ("enter third number :"))

#higher_number = max(_nmb1, _nmb2, _nmb3) # max retourne la valeur la plus haute parmi une énumération donné
#print(f"the highest number is {higher_number}")

# if _nmb1 > _nmb2:
#     if _nmb1 > _nmb3:
#         print(f'first number is the biggest {_nmb1}')
# else:
#     if _nmb2 > _nmb3:
#         print (f'first number is the biggest {_nmb2}')
#     else:
#         print (f'first number is the biggest {_nmb3}')


#Exo6
# _sentence = input("enter a sentence : ").lower()
# vowels = "aoieuy"
# count = 0
# for letter in _sentence:
#     if letter in vowels:
#         count += 1
# print(f"there are {count} vowels in the sentence")


#Exo 7

# number_enter = int(input ("enter a number into 10000 and 50000 :"))
# just_price = random.randint(10000, 50000)
# while number_enter != just_price:
#     if number_enter > just_price:
#         print('less')
#     else:
#         print('more')
#     number_enter = int (input("enter a new number"))

# print(f"you find the number {just_price}")

# secret_number = random.randint(1,100)
# found = False

# def price_guess():
#    while not found:
#        #user_number = int(input("Guess the number between 1 and 100 :"))
#         is_digit = False
#         while not is_digit:
#             user_input = input("Guess the number between 1 and 100 :")
#             is_digit = user_input.isdigit()
#             if is_digit:
#                  user_number = int(user_input)

#         if user_number < secret_number:
#            print("to lower")
#         if user_number > secret_number:
#            print("to hopper")
#         else:
#            print ("you found the secret number")
#            found = True

# price_guess()

#exo 8
# class Calculator:
#     def sum(_first_number, _second_number):
#         return int(_first_number) + int(_second_number)
#     def sub(_first_number, _second_number):
#         return int(_first_number) - int(_second_number)
#     def multiply(_first_number, _second_number):
#         return int(_first_number) * int(_second_number)
#     def divide(_first_number, _second_number):
#         return int(_first_number) / int(_second_number)

# _result = print(Calculator.sum(15, 18))
# _result = print(Calculator.sub(15, 18))
# _result = print(Calculator.multiply(15, 18))
# _result = print(Calculator.divide(15, 18))


# import Calculator
# calculator = Calculator.Calculator()
# print(calculator.add(1,1))
# print(calculator.add(1 ,1 ,2 ,8))
# print(calculator.sub(1,1))
# print(calculator.multi(2,5))
# print(calculator.divid(10,2))

# a = [1 ,2 ,3]
# b = a #b => réf de a
# b = a.copy() #copie la liste mais pas profonde juste les elements de base
#import copy
# b = copy.deepcopy(a) # copie profonde y compris des sous listes d'objets


# for i in b:
#     print (i)

# print("\n")
# b.append(4)

# for i in a:
#     print(i)

#exo 9
import Formular

Formular.add_formular()
Formular.show_formular()