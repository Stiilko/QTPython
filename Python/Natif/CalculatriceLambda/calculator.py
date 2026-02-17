class Calculator:
    def operation_math(_a, _b, _callback):
        print(f"ops on {_a} and {_b} : ")
        return _callback(_a, _b)
    
    _first_number = int(input("choose your first number : "))
    _second_number = int(input("choose your second number : "))
    result_add_lambda = operation_math(_first_number, _second_number, lambda x, y: x + y)
    result_mult_lambda = operation_math(_first_number, _second_number, lambda x, y: x * y)
    result_div_lambda = operation_math(_first_number, _second_number, lambda x, y: x / y)
    result_sub_lambda = operation_math(_first_number, _second_number, lambda x, y: x - y)

    print(result_add_lambda)
    print(result_mult_lambda)
    print(result_div_lambda)
    print(result_sub_lambda)
