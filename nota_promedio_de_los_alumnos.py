# Nota promedio de cada alumno
alumnos_notas = {}
print("Introduzca los alumnos y sus notas. Para terminar ingrese un nombre vacío")

while True:
    alumno = input("Introduzca el nombre del alumno: ")
    if alumno == "":
        print("Se ha terminado la introducción de alumnos y notas.")
        break
    nota = float(input("Introduzca la nota del alumno: "))
    if nota < 0 or nota > 10:
        print(
            "Nota inválida. Debe estar entre 0 y 10, no se ha guardado el alumno ni su nota."
        )
        continue
    if alumno in alumnos_notas:
        alumnos_notas[alumno].append(nota)
    else:
        alumnos_notas[alumno] = [nota]
    print(f"Agregado el alumno {alumno} con la nota {nota}.")

print()
for name in sorted(alumnos_notas.keys()):
    promedio = sum(alumnos_notas[name]) / len(alumnos_notas[name])
    print(f"{name}: {promedio:.2f}")
