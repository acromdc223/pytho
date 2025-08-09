"""
Esxribe un programa que
pregunte al
usuario por el numero de
horas trabajadas
y el costo por hora. Luego
inprime
"""

print("cuentas horas trabajaste?")
horas_trabajadas = int(input("> "))

print("cuanto ganas por hora?")
costo_hora = int(input("> "))

ganancia_total = horas_trabajadas * costo_hora

print("tu ganancia total es de:")
print(ganancia_total)

print("teniendo en cuenta tus horas trabajadas: {horas_trabajadas}, y tu ganancia por hora es: {costo_hora}, tu ganancia total es de: {ganancia_total}")

print("Eres Millonario" if costo_hora >= 100 else "chambea mas mi bro")

