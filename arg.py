def add_numbers(*args):
    return sum(args)

nums = list(map(int, input("Enter numbers separated by space: ").split()))
result = add_numbers(*nums)

print("Sum =", result)