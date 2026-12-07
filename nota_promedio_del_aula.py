# Nota promedio del aula
contador = 0
suma = 0
alumnos_notas = {}
print("Introduzca los alumnos y sus notas. Para terminar ingrese un nombre vacío")
while True:
    alumno = input("Introduzca el nombre del alumno: ")
    if alumno == "":
        break
    if alumno in alumnos_notas:
        print("Alumno existente, ingrese otro nombre.")
    else:
        nota = float(input("Introduzca la nota del alumno: "))
        if nota < 0 or nota > 10:
            print("Nota inválida. Debe estar entre 0 y 10.")
        else:
            alumnos_notas[alumno] = nota
            suma += nota
            contador += 1

if contador > 0:
    print("Los alumnos y sus notas son:", alumnos_notas)
    print(f"La nota promedio es: {suma / contador:.2f}")
else:
    print("No se ingresaron notas.")
