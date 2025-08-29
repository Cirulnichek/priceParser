import time

start = time.perf_counter()

import pandas as pd
from parsers import parseWb

input_name = input("Введите входной файл: ")
output_name = input("Введите выходной файл: ")
df = pd.read_excel(input_name).dropna(axis=1, how="all").dropna(how="all")
df.columns = df.iloc[0]
df = df[1:]
df.set_index(df.columns[0], inplace=True)
print("Подождите...")
df = df.map(lambda x: parseWb(x))
print("Готово")