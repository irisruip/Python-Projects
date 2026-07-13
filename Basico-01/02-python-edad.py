""" Calculadora de edad.
Pregunta:
¿En qué año naciste?
Y responde:
Tienes (la edad que sea)."""

from datetime import date

year_user = int(input("Ingrese su año de nacimiento: "))

current_year = date.today().year

edad = current_year - year_user

print(f"Su edad es: {edad}")