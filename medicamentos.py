#Valores base
valor_medicamentos = 60000
valor_despacho = 8000

#Entrada de datos
edad = int(input("Ingrese su edad: "))
tramo = input("Ingrese su tramo (A, B, C o D): ").upper()

#descuento medicamentos

descuento_medicamentos = 0

if edad <= 30:
    if tramo == 'A' or tramo == 'B':
        descuento_medicamentos = 0.18
    elif tramo == 'C' or tramo == 'D':
        descuento_medicamentos = 0.12

elif edad >= 31 and edad <= 60:
    if tramo == 'A' or tramo == 'B':
        descuento_medicamentos = 0.12
    elif tramo == 'C' or tramo == 'D':
        descuento_medicamentos = 0.08

else:
    descuento_medicamentos = 0 

#calculo valor medicamentos
valor_final_medicamentos = valor_medicamentos - (valor_medicamentos * descuento_medicamentos)

#descuento despacho

descuento_despacho = 0
#descuento por tramo
if tramo == 'A' or tramo == 'B':
    descuento_despacho = 0.10

#descuento adicional por edad
if edad >= 55:
    descuento_despacho += 0.05

#calculo valor despacho
valor_final_despacho = valor_despacho - (valor_despacho * descuento_despacho)

#reultados

print("\nResultados: ")
print("El valor del medicamento es: ", int(valor_final_medicamentos))
print("El valor del despacho es: ", int(valor_final_despacho))