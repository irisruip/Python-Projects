""" Tabla de multiplicar.
El usuario escribe:
7
y el programa imprime:
7 x 1 = 7
...
7 x 10 = 70 """

numero = int(input("Ingrese un numero entero: "))

for i in range(1,11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")