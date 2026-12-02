# Testing de palíndromos en Python

**Autor:** Ángel Barba Fernández  
**Módulo:** Puesta en Producción Segura  
**Centro:** CPIFP Alan Turing

## Descripción

Aplicación de consola que solicita frases al usuario y determina si son palíndromas. La función `esPalindromo(cadena)` ignora espacios, puntuación, símbolos, mayúsculas y signos diacríticos. La letra `ñ` se conserva como letra independiente del alfabeto español.

El proyecto incorpora pruebas unitarias con `unittest`, incluyendo entradas normales, casos límite y argumentos de tipo incorrecto.

## Requisitos

- Python 3.10 o superior.
- No requiere paquetes externos; utiliza `unicodedata` y `unittest`, incluidos en la biblioteca estándar.

## Estructura

```text
PPS_Unidad1_Testing_Python/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── modulo1/
│       ├── __init__.py
│       └── funciones.py
├── tests/
│   ├── __init__.py
│   └── test_funciones.py
├── evidencias/
│   ├── evidencia_pruebas.png
│   ├── evidencia_aplicacion.png
│   └── salidas de consola
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

## Instalación y ejecución

### Windows (PowerShell)

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m src.main
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m src.main
```

Escribe una frase para comprobarla. El programa seguirá preguntando hasta que se introduzca `salir`.

## Ejecutar las pruebas

Desde el directorio raíz:

```bash
python -m unittest discover -v
```

Las pruebas comprueban frases palíndromas y no palíndromas, acentos, diéresis, signos, espacios, números, cadena vacía, ñ, Unicode combinado y tipos inválidos.

## Criterios de diseño

- La aplicación solo se ejecuta al invocar `python -m src.main`; importar el módulo no solicita datos por teclado.
- La función valida que el argumento sea `str` y lanza `TypeError` cuando no lo es.
- Una cadena vacía o sin caracteres alfanuméricos se considera palíndroma.
- La normalización conserva la `ñ` para no confundirla con la `n`.

## Repositorio público

https://github.com/angelbarba24/PPS_Unidad1_Testing_Python

## Evidencias de ejecución

**Pruebas unitarias (9 métodos superados):**

![Evidencia de unittest](evidencias/evidencia_pruebas.svg)

**Ejecución interactiva de la aplicación:**

![Evidencia de la aplicación](evidencias/evidencia_aplicacion.svg)

Las imágenes representan las salidas registradas al ejecutar los comandos en el entorno de desarrollo. Para acreditar el hostname de una VM personal, deben sustituirse por capturas tomadas directamente en esa máquina virtual.

## Licencia

MIT. Consulta el fichero `LICENSE`.
