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

MAX_INPUT_SIZE = 100  # Protección anti DoS


def limpiar_cadena(cadena):
    """Normaliza y elimina tildes."""
    nfkd = unicodedata.normalize("NFKD", cadena)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def esPalindromo(cadena):
    """Verifica si una cadena es palíndroma ignorando espacios, tildes y símbolos."""
    if len(cadena) > MAX_INPUT_SIZE:
        return False

    cadena = limpiar_cadena(cadena)

    cadena_limpia = "".join(
        char.lower() for char in cadena if char.isalnum()
    )

    return cadena_limpia == cadena_limpia[::-1]