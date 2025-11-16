"""
charfun.py
Programa que determina si una cadena proporcionada por el
usuario es palíndroma. Para ello se preguntará por teclado al
usuario tantas veces como quiera hasta que escriba la palabra
salir.

Última Modificación. 21/11/2024
Autor. Gregorio Coronado Morón / Modificado para solución de acentos y DoS
Dependencias. unicodedata
"""

import unicodedata

# Tamaño máximo permitido (protección anti DoS por entrada) Diego Pacheco
MAX_INPUT_SIZE = 100   

def limpiar_cadena(cadena):
    """Normaliza texto y elimina tildes."""
    # Normaliza para separar letras de sus acentos
    nfkd = unicodedata.normalize("NFKD", cadena)

    # Elimina los caracteres de combinación (acentos, diéresis...)
    sin_tildes = "".join(
        c for c in nfkd
        if not unicodedata.combining(c)
    )

    return sin_tildes


def esPalindromo(cadena):
    """
    Función que verifica si una cadena es palíndroma.
    Ignora espacios, mayúsculas, puntuación y tildes.
    """

    # Protección contra cadenas enormes (DoS) Diego Pacheco
    if len(cadena) > MAX_INPUT_SIZE:
        return False

    # Limpieza de acentos
    cadena = limpiar_cadena(cadena)

    # Filtrar solo letras y números unicode
    cadena_limpia = ''.join(
        char.lower()
        for char in cadena
        if char.isalnum()
    )

    return cadena_limpia == cadena_limpia[::-1]


if __name__ == "__main__":
    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")

        if frase.lower() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")
