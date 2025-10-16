number1 = int(input("Введите целое число: "))#запрашиваем число
number2 = int(input("Введите еще одно целое число: "))#запрашиваем второе число
result = number1 if number1 < number2 else number2 if number1 >number2 else "они равны"
print(result ) 