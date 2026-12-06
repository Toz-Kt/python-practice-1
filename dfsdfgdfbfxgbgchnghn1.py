with open("prueba.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Estoy aprendiendo a guardar texto xd.")

with open("prueba.txt", "r", encoding="utf-8") as archivo:
    texto = archivo.read()

print(texto)