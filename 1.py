import pandas as pd

#1 задание
print('задание')
series_obj = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
print(series_obj)

print('1 задание')
print(series_obj.loc['d'])

print('2 задание')
print(series_obj.iloc[1])

print('3 задание')
series_obj['f'] = 6
print(series_obj)

print('4 задание')
print(series_obj[2:5].values)

print('5 задание')
data = [[1, 2], [5, 3], [3.7, 4.8]]
df = pd.DataFrame(data, columns=['col1', 'col2'])
print(df)

print('6 задание')
print(df['col1'][2])

print('7 задание')
df.iloc[1, 1] = 9
print(df)

print('8 задание')
print(df.iloc[1:])

print('9 задание')
df['col3'] = df['col1'] * df['col2']
print(df)
