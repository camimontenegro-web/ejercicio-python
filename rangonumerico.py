#ingreso de rango

from random import randint


num1 = int(input("Ingrese limite inferior: "))
num2 = int(input("Ingrese limite superior: "))

#validar que num1 sea menor
while num1 >= num2:
    print("El limite inferior debe ser menor.")
    num1 = int(input("Ingrese limite inferior: "))
    num2 = int(input("Ingrese limite superior: "))

#generar numero aleatorio

num = randint(num1, num2)

#ajustar si es impar
if num % 2 != 0:

    if num + 1 <= num2:
        num = num + 1
    else:
        num = num - 1

#primer intento

intento1 = int(input("\nIntente adivinar el numero: "))

if intento1 == num:
    print("¡Felicidades! Adivinaste el primer intento")

else:
    if intento1 < num:
        print("El numero es mayor que ", intento1)
    else:
        print("El numero es menor que ", intento1)

    #segundo intento

    intento2 = int(input("\nIntente adivinar nuevamente: "))

    if intento2 < num:
        print("El numero es mayor que ", intento2)
    else:
        print("El numero es menor que ", intento2)

print("Te dare una pista: ")

#ver cual intento estuvo mas cerca
distancia1 = abs(num - intento1)
distancia2 = abs(num - intento2)
if distancia1 < distancia2:
    print(f"El numero esta mas cerca de {intento1} que de {intento2}")

elif distancia2 < distancia1:
    print(f"El numero esta mas cerca de {intento2} que de {intento1}")

else:
    print("Ambos intentos estan a la misma distancia del numero.")

#tercer intento

intento3 = int(input("\nIntente adivinar por ultima vez: "))

if intento3 == num:
    print("¡Felicidades! Adivinaste el numero")

else:
    print("Prediste")
    print("El numero correcto era: ", num)