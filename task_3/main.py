day = int(input("введите день: "))
month = int(input("введите месяц: "))

if 1 <= day <= 31 and 1 <= month <= 12: # проверка на кол во дней и месяцев
    if month in [4,6,9,11] and day > 30: # проверка на месяцы с 31 днями
        print("Ошибка")
    elif month == 2 and day > 28: #проверка на февраль
        print("Ошибка")
    else:
        if month == 12 or 1 <= month <= 2: # проверка уже на пору года
            season = "зима"
        if 3 <= month <= 5:           
                season = "весна"
        if 6 <= month <= 8:
                season = "лето"
        if 9 <= month <= 11:
                season = "осень"


        print(season)
else:
    print("Ошибка ввода")
