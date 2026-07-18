def outer():
    print("Outer function")

    def inner():
        print("Inner function")

    inner()

outer()

############ Ex-2 :: Generate Bill Receipt for student course payment ##############
def process_payments(student_name,course_fees,paid_amount):
    def validate_payment():
        if paid_amount <=0:
            return False
        if paid_amount > course_fees:
            return False
        return True
    def calculate_balance():
        return course_fees - paid_amount
    def generate_receipt():
        print("Payment receipt")
        print("""""""""""""""""")
        print("Student Name: ", student_name)
        print("Course Fees: ", course_fees)
        print("Paid Amount: ", paid_amount)
        print("Balance",balance)

    if validate_payment():
        balance = calculate_balance()
        generate_receipt()
    else:
        print("Invalid payment")

process_payments("Deepika",25000,10000)


def f1(a, b):
    return a+b

def f2(a:int, b:int) -> int:
    return a+b

result = f2(10,20)
print(result, type(result))

result = f2("Hi","Hello")
print(result, type(result))

## Shopping cart bill calculation

def shopping_cart_bill(cart_amount):
    def calculate_discount():
        if cart_amount >= 5000:
            return cart_amount * 0.02
        elif cart_amount >= 3000:
            return cart_amount * 0.01
        else:
            return 0

    def calculate_delivery_charge():
        if cart_amount >= 1000:
            return 0
        else:
            return 50

    def generate_bill():
        discount = calculate_discount()
        delivery_charge = calculate_delivery_charge()

        final_amount =  cart_amount + delivery_charge
        print("\n========== SHOPPING CART BILL ==========")
        print(f"Cart Amount      : ₹{cart_amount:.2f}")
        print(f"Discount         : ₹{discount:.2f}")
        print(f"Delivery Charge  : ₹{delivery_charge:.2f}")
        print("----------------------------------------")
        print(f"Final Bill       : ₹{final_amount:.2f}")
        print("========================================")

        # Call the nested function

    generate_bill()
cart_amount = float(input("Enter cart amount: "))
shopping_cart_bill(cart_amount)
