from collections import Counter

text = input("Введите строку: ")

# Удаляем пробелы
filtered = text.replace(" ", "")

# Подсчитываем количество каждого символа
counter = Counter(filtered)

# Получаем три самых распространённых символа
top3 = counter.most_common(3)

print("Три самых распространённых символа:")
for char, count in top3:
    print(f"'{char}' — {count} раз(а)")
