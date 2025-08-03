import math

#Задание 1
sideA = 0.3
sideB = 0.4
sideC = 0.5

p = (sideA + sideB + sideC) / 2

S = math.sqrt(p * (p - sideA) * (p - sideB) * (p - sideC))

print("Площадь треугольника:", round(S, 2))

#Задание 2
priceApple = 2
finalPrice = 2 * 6

print("Цена 6 яблок:", finalPrice,"$")

#Задание 3
oneLiter = 1.2
fuelPer100km = 8
distance = 100

pricePerkm = ( fuelPer100km / 100) * oneLiter
totalPrice = pricePerkm * distance

print("Стоимость топлива для поездки:",totalPrice,"$")

