"""
main.py – Ejecutable principal de la aplicación.
Diego Pacheco
"""

from charfun import esPalindromo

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
