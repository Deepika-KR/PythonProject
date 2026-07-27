class Calculator:
    def add(self,a,b):
        return a+b

    def add(self,a,b,c):
        return a+b+c

calc = Calculator()
# calc.add(1,2)
print(calc.add(1,2,3))

# Note: If we create methods with same name, latest method will replace previous method.
