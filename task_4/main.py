number1 = int(input("Введите целое число: "))#запрашиваем число
number2 = int(input("Введите еще одно целое число: "))#запрашиваем второе число
number3 = int(input("Введите еще одно целое число: "))#запрашиваем третье число
if number1>number2 and number1>number3:# если перове больше второго и третьего то первое самое большое
    print(number1)
elif number2>number3 and number2>number1:
    print(number2)
elif number3>number2 and number3>number1:
        print(number3)
else:
    print("все числа равны")