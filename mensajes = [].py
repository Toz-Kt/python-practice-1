mensajes = []

while True:
    texto = input("Tú: ")
    if texto == "salir":
        break
    mensajes.append({"role": "user", "content": texto})
    print(mensajes)
