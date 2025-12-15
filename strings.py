#text variables

text = "NAMAste"
text2 = "NEPal"
text3 = "abhello\taklkldl\tkhello"
title_text = "this is a title"
reversed_text = text[::-1]
print(reversed_text)
print(text3.count("hello"))

#text transformations

print(text.capitalize())
print(text.lower())
print(text.upper())
print(text.casefold())
print(title_text.title())

#text functions
encoded_text = text.encode("utf-8")
print(encoded_text)

print(text2.endswith("al"))
print(text3.expandtabs(14))

#join and split text
words = ["Hello", "world", "from", "Python"]
joined_text = "-/".join(words)
print(joined_text)

split_text = joined_text.split("-/")
print(split_text)
