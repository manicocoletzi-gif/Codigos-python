print("== Registro de calificaciones ==")

cantidad = int(input("¿Cuántos alumnos vas a registrar? "))

alumnos = []

for i in range(cantidad):

    nombre = input("Nombre del alumno: ")

    c1 = float(input("Calificación 1: "))
    while c1 < 0 or c1 > 10:
        print("Error: debe ser de 0 a 10.")
        c1 = float(input("Captura de nuevo: "))

    c2 = float(input("Calificación 2: "))
    while c2 < 0 or c2 > 10:
        print("Error: debe ser de 0 a 10.")
        c2 = float(input("Captura de nuevo: "))

    c3 = float(input("Calificación 3: "))
    while c3 < 0 or c3 > 10:
        print("Error: debe ser de 0 a 10.")
        c3 = float(input("Captura de nuevo: "))

    promedio = (c1 + c2 + c3) / 3

    if promedio >= 6:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    alumnos.append([nombre, promedio, estado])

print("== Reporte final ==")

for alumno in alumnos:
    print("Nombre:", alumno[0])
    print("Promedio:", alumno[1])
    print("Estado:", alumno[2])
    print("-------------------")