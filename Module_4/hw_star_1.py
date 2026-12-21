a = "listen"
b = "silent"
# сравниваем буквы без учета регистра
is_anagram = sorted(a.lower()) == sorted(b.lower())
print(is_anagram)
