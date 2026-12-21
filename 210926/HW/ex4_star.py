secret = "python"
guessed = set()
errors = 0

while errors < 6:
    letter = input("Буква: ").strip().lower()
    if len(letter) != 1 or not letter.isalpha():
        continue
    if letter in guessed:
        # за повторную попытку ошибку не считаем
        continue

    guessed.add(letter)
    if letter not in secret:
        errors += 1

    word = ""
    for char in secret:
        word += char if char in guessed else "_"
    print(word, "Ошибок:", errors)

    if word == secret:
        print("Угадал!")
        break
else:
    print("Попытки закончились. Слово:", secret)
