from car_factory import Car_Factory
from menu import Menu

# factory = Car_Factory("myFactory")

# menu = Menu(factory)
# menu.run()


'''cours callback et lambdas'''


#callback avec 1 param

# def greets_user(_callback):
#     print("welcome")
#     _callback([10, 12, 15])

# def show_name(_name):
#     print(f"user name : {_name}")

# greets_user(show_name)



# #callback avec plusieurs params 
def operation_math(_a, _b, _callback):
     print(f"ops on {_a} and {_b} : ")
     return _callback(_a, _b) # callback 2 params

# def add(_x, _y):
#     return _x + _y

# def mult(_x, _y):
#     return _x * _y

# result_add = operation_math(5,3,add)
# result_mult = operation_math(5,3,mult)
# print(result_add)
# print(result_mult)


#lambdas simples 
def operation(_numbers, _callback):
    my_list = []
    for _value in _numbers:
        my_list.append(_callback(_value))
    return my_list
    
result = operation([1,2,3,4], lambda x: x + 10)
print(result)

result_add = operation_math(5,3, lambda x , y : x + y)
print(result_add)





'''cours callback et lambdas'''
