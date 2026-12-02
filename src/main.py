"""Punto de entrada de la aplicación interactiva de palíndromos."""

from .modulo1.funciones import esPalindromo


def main() -> None:
    """Solicita frases hasta que el usuario escriba 'salir'."""
    print("Comprobador de palíndromos")

    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")

        if frase.strip().casefold() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
