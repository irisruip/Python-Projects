""" Sistema de notas.
Pide una nota.
Debe responder:
Excelente
o
Aprobado
o
Reprobado """

nota_user = float(input("Ingrese su nota: "))

if nota_user >= 15:
    print("Excelente")
elif nota_user >= 10:
    print("Aprobado")
else:
    print("Reprobado")