str2 = "banana"
for ch in str2:
    if str2.count(ch) > 1:
        print("Most repeated character:", ch)
        break
    else:
        print("Not repeated character:", ch)