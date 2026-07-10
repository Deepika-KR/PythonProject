from collections import Counter
text = "banana"
char_counts = Counter(text)
print(char_counts)

text = "banana"

# Iterate over unique characters only
char_counts = {char: text.count(char) for char in set(text)}

print(char_counts)
