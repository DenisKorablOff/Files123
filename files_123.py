# Шаг 1: считаем количество строк в каждом файле
file_names = ["1.txt", "2.txt", "3.txt"]  # Замени имена файлов, если нужно
file_line_counts = []
for file_name in file_names:
    with open(file_name, "r", encoding="utf-8") as f:
        lines = f.readlines()
        line_count = len(lines)
        file_line_counts.append((file_name, line_count))

print("Исходные данные:", file_line_counts)

# Шаг 2: сортируем по количеству строк
file_line_counts_sorted = sorted(file_line_counts, key=lambda x: x[1])

print("Отсортированные:", file_line_counts_sorted)

# Шаг 3: объединяем файлы в итоговый с соблюдением правил
output_file = "result.txt"  # название итогового файла
with open(output_file, "w", encoding="utf-8") as out_f:
    for file_name, line_count in file_line_counts_sorted:
        # Записываем служебную информацию
        out_f.write(f"{file_name}\n")
        out_f.write(f"{line_count}\n")
        # Записываем содержимое файла
        with open(file_name, "r", encoding="utf-8") as in_f:
            contents = in_f.read()
            out_f.write(contents)
            if not contents.endswith("\n"):  # при необходимости добавляем перенос строки
                out_f.write("\n")

# Шаг 3-1: Проверка наличия файла result.txt
import os
if os.path.exists("result.txt"):
    print("Файл существует")
else:
    print("Файл не найден")

