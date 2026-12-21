text1 = "ai tools help learn"
text2 = "ai python help programming"
unique_to_one = set(text1.split()) ^ set(text2.split())
print(unique_to_one)
