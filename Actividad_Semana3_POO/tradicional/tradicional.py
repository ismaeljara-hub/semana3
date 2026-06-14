# Programa utilizando Programación Tradicional

def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = input("Ingrese la edad: ")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    print("\n--- Información de la Mascota ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)