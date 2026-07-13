""" Mini menú.
Debe verse así:
1. Saludar
2. Mostrar fecha
3. Salir
Usa if.
No funciones todavía. """
from datetime import date


while True:
    print("1. Saludar")
    print("2. Mostrar fecha")
    print("3. Salir")
    opcion = int(input("Ingrese una opcion del 1 al 3: "))
    
    if opcion == 1:
        print("Holissssssssssss")
    elif opcion == 2:
        fecha_actual = date.today()
        print(f"La fecha actual es: {fecha_actual}")
    else:
        opcion ==  3
        print("Chau")
        break
