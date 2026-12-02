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
│   ├── salida_aplicacion.txt
│   └── salida_unittest.txt
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

## Instalación y ejecución

### Kali Linux / Ubuntu / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m src.main
```

### Windows (PowerShell)

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m src.main
```

Escribe una frase para comprobarla. El programa seguirá preguntando hasta que se introduzca `salir`.

## Ejecutar las pruebas

Desde el directorio raíz:

```bash
python -m unittest discover -v
```

He ejecutado la batería de pruebas en Kali Linux. El resultado fue **9 métodos ejecutados y OK**. La transcripción está en [evidencias/salida_unittest.txt](evidencias/salida_unittest.txt).

Las pruebas comprueban frases palíndromas y no palíndromas, acentos, diéresis, signos, espacios, números, cadena vacía, ñ, Unicode combinado y tipos inválidos.

## Criterios de diseño

- La aplicación solo se ejecuta al invocar `python -m src.main`; importar el módulo no solicita datos por teclado.
- La función valida que el argumento sea `str` y lanza `TypeError` cuando no lo es.
- Una cadena vacía o sin caracteres alfanuméricos se considera palíndroma.
- La normalización conserva la `ñ` para no confundirla con la `n`.

## Evidencias y documentación

- [Registro de ejecución interactiva](evidencias/salida_aplicacion.txt).
- [Registro de pruebas unitarias](evidencias/salida_unittest.txt).
- Las ocho capturas originales de mi máquina virtual Kali Linux se incorporan al informe y al paquete ZIP de entrega junto con este código.

## Repositorio público

https://github.com/angelbarba24/PPS_Unidad1_Testing_Python

## Licencia

MIT. Consulta el fichero `LICENSE`.
