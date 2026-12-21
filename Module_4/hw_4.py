text = "Hello, world! How are you?"
cleaned = text
for mark in ",.!?;:":
    cleaned = cleaned.replace(mark, "")
print(cleaned)
