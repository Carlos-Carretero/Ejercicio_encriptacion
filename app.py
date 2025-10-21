import bcrypt
import pyfiglet

ARCHIVO_HASHES = "hashes.txt"

def encriptar_mensaje(mensaje):
    mensaje_bytes = mensaje.encode('utf-8')
    hashed = bcrypt.hashpw(mensaje_bytes, bcrypt.gensalt())
    return hashed.decode('utf-8')

def guardar_texto_y_hash(texto, hash_texto):
    with open(ARCHIVO_HASHES, "a", encoding="utf-8") as archivo:
        archivo.write(f"{texto}|{hash_texto}\n")

def leer_hashes():
    datos = []
    try:
        with open(ARCHIVO_HASHES, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                if "|" in linea:
                    texto, hash_ = linea.strip().split("|", 1)
                    datos.append((texto, hash_))
    except FileNotFoundError:
        pass
    return datos

def crear_recuadro(datos):
    # Encabezados
    encabezado_texto = "Texto"
    encabezado_hash = "Hash"

    # Encontrar anchos máximos de columnas
    ancho_texto = max(len(encabezado_texto), *(len(t[0]) for t in datos)) + 2
    ancho_hash = max(len(encabezado_hash), *(len(t[1]) for t in datos)) + 2

    ancho_total = ancho_texto + ancho_hash + 3  # 3 para las barras y espacios

    # Crear líneas del recuadro
    linea_superior = "+" + "-" * ancho_texto + "+" + "-" * ancho_hash + "+"
    linea_encabezado = (
        "| " + encabezado_texto.ljust(ancho_texto - 2) +
        "| " + encabezado_hash.ljust(ancho_hash - 2) + "|"
    )
    linea_division = linea_superior

    # Construir contenido
    lineas_contenido = []
    for texto, hash_ in datos:
        fila = (
            "| " + texto.ljust(ancho_texto - 2) +
            "| " + hash_.ljust(ancho_hash - 2) + "|"
        )
        lineas_contenido.append(fila)

    linea_inferior = linea_superior

    # Unir todo
    recuadro = [
        linea_superior,
        linea_encabezado,
        linea_division,
        *lineas_contenido,
        linea_inferior
    ]

    return "\n".join(recuadro)

def main():
    mensaje = input("Escribe el mensaje o contraseña a encriptar: ")
    hash_resultado = encriptar_mensaje(mensaje)
    guardar_texto_y_hash(mensaje, hash_resultado)

    datos = leer_hashes()
    recuadro_ascii = crear_recuadro(datos)

    print("\nHashes guardados:\n")
    print(recuadro_ascii)

if __name__ == "__main__":
    main()
