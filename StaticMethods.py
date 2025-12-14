class Calculator:

    @staticmethod
    def add(*args): #multi parameter
        return sum(args)
    @staticmethod
    def sub(a, b):
        return a-b
    @staticmethod
    def prod(a, b):
        return a*b
    @staticmethod
    def div(a, b):
        return a/b

if __name__=="__main__":
    print(Calculator.add(1,2,3,4,5,6))