while True:
    number1 = input('Введите первое число: ')
    try:
        number1 = int(number1)
    except ValueError:
        print('Неккоректный ввод. Попробуйте снова.')
        continue
    break

while True:
    number2 = input('Введите второе число: ')
    try:
        number2 = int(number2)
    except ValueError:
        print('Неккоректный ввод. Попробуйте снова.')
        continue
    break
sum = number1 + number2
print(f'{number1} + {number2} = {sum}')