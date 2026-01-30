nombres = ["juan", "ana", "pedro", "luis", "maria"]
edades = [20, 22, 19, 21, 23]
calificaciones = [8, 6, -1, 9, 5]

suma = 0
contador = 0

print("Lista de estudiantes:")

for i, (nombre, edad, nota) in enumerate(zip(nombres, edades, calificaciones), start=1):

    print(f"Estudiante {i}")
    print(f"Nombre: {nombre}")
    print(f"Edad: {edad}")
    print(f"Nota: {nota}")

    if nota == -1:
        print("Estudiante retirado.")
        print("Programa finalizado.")
        break

    if nota < 6:
        print("Reprobado.")
        continue

    print("Aprobado.")

    suma += nota
    contador += 1

if contador > 0:
    promedio = suma / contador
    print(f"Promedio de aprobados: {promedio:.2f}")