x = int(input("введите x: "))
y = int(input("введите y: "))

if x>0 and y>0: # проверка на x и y
    print("1 четверть")
elif x<0 and y > 0: 
        print("2 четверть")
elif x<0 and y< 0: 
        print("3 четверть")
elif x>0 and y<0:
    print("4 четверть")
elif x==0 and y==0 :
    print("начало координат")

else:
      print("точка лежит на оси ")
