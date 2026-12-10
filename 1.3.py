text = input("Введите текст: ")

letters = 0
digits = 0
puncts = 0
spaces = 0
punct_chars = ".,!?:;"

for ch in text:
    if ch.isalpha():        # буква (кириллица или латиница)
        letters += 1
    elif ch.isdigit():      # цифра
        digits += 1
    elif ch in punct_chars: # знак препинания
        puncts += 1
    elif ch == " ":         # пробел
        spaces += 1

print(f"букв = {letters}")
print(f"цифр = {digits}")
print(f"знаков препинания = {puncts}")
print(f"пробелов = {spaces}")
