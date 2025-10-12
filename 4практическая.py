a = int(input('Введите число -'))
b = int(input('Введите число -'))
n = 0
if a < b:
    for i in range(b-1,a,-1):
        print(i)
        n += 1
    print('количество чисел:', n)
else:
    print('ошибка. a > b')
