"""Funciones para determinar si una cadena es un palíndromo."""

import unicodedata


def esPalindromo(cadena: str) -> bool:
    """Indica si ``cadena`` es palíndroma.

    Para la comparación se ignoran los espacios, los signos de puntuación,
    los símbolos y las diferencias entre mayúsculas y minúsculas. También se
    eliminan los signos diacríticos (por ejemplo, las tildes de las vocales y
    la diéresis). La letra ñ se conserva como letra independiente del alfabeto
    español.

    Args:
        cadena: Texto que se desea comprobar.

    Returns:
        ``True`` si el texto normalizado se lee igual en ambos sentidos;
        ``False`` en caso contrario.

    Raises:
        TypeError: Si el argumento no es una cadena de texto.

    Nota:
        Una cadena vacía o formada únicamente por caracteres que se ignoran
        se considera palíndroma, porque no existe ningún carácter que rompa
        la simetría.
    """
    if not isinstance(cadena, str):
        raise TypeError("El argumento 'cadena' debe ser de tipo str.")

    # NFC compone secuencias equivalentes, por ejemplo 'n' + tilde combinada.
    texto = unicodedata.normalize("NFC", cadena).casefold()
    caracteres_limpios = []

    for caracter in texto:
        # La ñ es una letra propia del español, no una variante de la n.
        if caracter == "ñ":
            caracteres_limpios.append(caracter)
            continue

        # NFD separa las letras de sus marcas diacríticas.
        caracter_descompuesto = unicodedata.normalize("NFD", caracter)
        for parte in caracter_descompuesto:
            if unicodedata.category(parte) == "Mn":
                continue
            if parte.isalnum():
                caracteres_limpios.append(parte)

    cadena_limpia = "".join(caracteres_limpios)
    return cadena_limpia == cadena_limpia[::-1]
