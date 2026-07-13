""" Calculadora de IMC.
Debe pedir:
peso
altura
y mostrar:
Tu IMC es (el correspondiente)"""

peso_user = float(input("Ingrese su peso: "))

altura_user = float(input("Ingrese su altura: "))

imc = peso_user/(altura_user)**2

print(f"Su IMC es: {imc}")