
import os

nombre_archivo = input("Ingrese el nombre del archivo que desea mover: ")   
accion = input("Ingrese la acción que desea realizar (mover o crear): ")

if accion.lower() == "mover":
    destino = input("Ingrese la ruta de destino: ")
    try:
        os.rename(nombre_archivo, os.path.join(destino, nombre_archivo))
        print(f"El archivo {nombre_archivo} ha sido movido a {destino}.")
    except Exception as e:
        print(f"No se pudo mover el archivo: {e}")
elif accion.lower() == "crear":
    nombre = input("Ingrese el nombre del archivo que desea crear: ")
    try:
        with open(nombre, 'w') as archivo:
            archivo.write("")  # Crea un archivo vacío
        print(f"El archivo {nombre} ha sido creado.")
    except Exception as e:
        print(f"No se pudo crear el archivo: {e}")
else:
    print("Acción no reconocida. Por favor, ingrese 'mover' o 'crear'.")