fruits=['banana','apple','sugarcane','grapes','orange']
print(fruits)

fruits.append('mango')
fruits.append('tomatoes')
fruits.append('quava')
print(fruits)

fruits.remove(fruits[0])
fruits.remove(fruits[1])
fruits.remove(fruits[2])
print(fruits)

for fruit in fruits:
    print(f'my favourite fruit is:{fruit}')
