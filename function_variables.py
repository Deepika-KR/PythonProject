def test():
    msg = "Hi welcome to the program"  # Variable declared inside a function is local variable
    print(msg)

test()

def demo():
    msg = "Hello Python"
    print(msg)
test()
demo()

# Global variable
msg = "Welcome to Gen AI"
def test():
    msg = "Welcome to Python"
    print(msg)
def demo():
    print(msg)
test()
demo()

msg = "Welcome to AI Training"

## global Keyword
def test():
  msg  = "Welcome to Python"
  print(msg)

def demo():
    global msg
    msg = "Welcome to JAVA"
    print(msg)

test()
demo()
print(msg)


