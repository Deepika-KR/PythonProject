sentence = input("Enter sentence: ")
words = sentence.split()
result =""
for word in words:
    result += word[::-1] + " "
print("Reversed words:",result.strip())