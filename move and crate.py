
import os

nombre_archivo = input("Ingrese el nombre del archivo que desea mover: ")   
accion = input("Ingrese la acción que desea realizar (mover o crear): ")

if accion.lower() == "mover":
    destino = input("Ingrese la ruta de destino: ")
    try:
        os.makedirs(destino, exist_ok=True)
        ruta_final = os.path.join(destino,os.path.basename(nombre_archivo))
        os.rename(nombre_archivo, ruta_final)
        print(f"El archivo se ha movido a {destino}.")
    except OSError as e:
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