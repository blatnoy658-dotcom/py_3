# Функции в Python


var = 1
def pifagor(a: int,  b: int) :
    return (a ** 2 + b ** 2) ** 0.5

num_1 = int(input('Введите значение первый катет: '))
num_2 = int(input('Введите значение второй катет: '))
# noinspection NonAsciiCharacters
с_1 = pifagor(num_1, num_2)
# noinspection NonAsciiCharacters
с_2 = pifagor(3, 4)
print(f'гипотенуза равна: {с_1:.1f}')
print(f'гипотенуза равна: {с_2:.1f}')



def avg(lst: list):
    return sum(lst) / len(lst)


a = avg ([1, 2, 3, 4, 5])
b = avg ([i for i in range(1, 100)])
print (f'Cреднее арифметическое чисед из списка: {a}')
print (f'Cреднее арифметическое чисед от 1 до 100: {b}')

#  SQLite3
import sqlite3

import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt

conn = sqlite3.connect('sqlite-sakila.db')



# 3. Получения списка таблиц
df_table = pd.read_sql_query('Select name FROM sqlite_master WHERE type  = "table"', conn)
print(f'Список таблиц: {df_table}')

# 4. Анализ структуры таблиц film
df_film = pd.read_sql_query('SELECT * FROM film ', conn)
print(df_film.head())
print(df_film.isnull().sum())


# 5. Количество фильмов по годам с визуализацией (matplotlib)
query = """
SELECT release_year
FROM film
"""
df_year = pd.read_sql_query(query, conn)
print(df_year.head())










# 6.Распределения длительности фильмов (seaborn)
df_lengths = pd.read_sql_query('SELECT length FROM film', conn)
plt.figure(figsize=(8, 5))
sns.histplot(data=df_lengths, x='length', bins=20, kde=True)
plt.xlabel('Длительность фильма')
plt.ylabel('Количество фильмов')
plt.title('Распределение длительности фильмов')
plt.show()


