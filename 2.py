import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

# Исходные данные
data = [["Вжик", "Zipper the Fly", "fly", "0.7"],
        ["Гайка", "Gadget Hackwrench", "mouse", None],
        ["Дейл", "Dale", "chipmunk", "1"],
        ["Рокфор", "Monterey Jack", "mouse", "0.8"],
        ["Чип", "Chip", "chipmunk", "0.2"]]

# 1. Создание датафрейма и проверка типа последнего столбца
df = pd.DataFrame(data, columns=['ru_name', 'en_name', 'class', 'cheer'])
df['cheer'] = pd.to_numeric(df['cheer'], errors='coerce')  # Приведение к float, NaN для нечисловых значений
print("1. Датафрейм df:")
print(df)
print(f"Тип столбца cheer: {df['cheer'].dtype}")
print()

# 2. Число строк датафрейма
num_rows = len(df)
print(f"2. Число строк в датафрейме: {num_rows}")
print()

# 3. Число заполненных ячеек в последнем столбце
non_null_count = df['cheer'].count()
print(f"3. Число заполненных ячеек в столбце cheer: {non_null_count}")
print()

# 4. Значение на пересечении третьей строки и второго столбца
value = df.iloc[2, 1]  # Индексация с 0: третья строка = индекс 2, второй столбец = индекс 1
print(f"4. Значение в третьей строке, втором столбце: {value}")
print()

# 5. Срез строк со второй по четвертую и столбцов с первого по третий
df1 = df.iloc[1:4, 0:3]  # Строки 1-3 (индексы 1:4), столбцы 0-2 (индексы 0:3)
print("5. Срез df1 (строки 2-4, столбцы 1-3):")
print(df1)
print()

# 6. Присвоение названий столбцам (уже сделано в п.1, но для надежности)
df.columns = ['ru_name', 'en_name', 'class', 'cheer']
print("6. Датафрейм с названиями столбцов:")
print(df)
print()

# 7. Добавление столбца logcheer
df['logcheer'] = np.log(df['cheer'])  # np.log автоматически обрабатывает NaN
print("7. Датафрейм с добавленным столбцом logcheer:")
print(df)
print()

# 8. Построение столбиковой диаграммы для class
x = df['class'].unique()
y = df['class'].value_counts().values

plt.figure(figsize=(10, 6))
plt.bar(x, y, color=['skyblue', 'lightgreen', 'lightcoral'])
plt.title('Распределение героев по видам')
plt.xlabel('Вид героя')
plt.ylabel('Количество героев')
plt.grid(axis='y', alpha=0.3)

# Добавление подписей значений на столбцах
for i, v in enumerate(y):
    plt.text(i, v + 0.05, str(v), ha='center', va='bottom')

plt.tight_layout()
plt.show()

# Дополнительно выведем информацию о переменных x и y
print("8. Уникальные значения class (x):", x)
print("   Частоты значений (y):", y)