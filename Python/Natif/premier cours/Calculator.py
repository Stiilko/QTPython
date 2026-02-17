class Calculator:
    def __init__(slef):
        pass

    def add(self, *args) -> float:
        return sum(args)
    def sub(self, a,b) -> float:
        return a - b
    def multi(self, a,b) -> float:
        return a * b
    def divid(self, a,b) -> float:
        if b != 0:
            return a / b
        return "error : div by 0"