# Testing de palíndromos en Python

**Autor:** Ángel Barba Fernández  
**Módulo:** Puesta en Producción Segura  
**Centro:** CPIFP Alan Turing

## Descripción

En este proyecto hemos desarrollado una aplicación de consola en Python que solicita frases al usuario y determina si son palíndromas. Hemos implementado la función `esPalindromo(cadena)` para ignorar espacios, puntuación, símbolos, mayúsculas y signos diacríticos. Hemos conservado la letra `ñ` como letra independiente del alfabeto español.

También hemos incorporado pruebas unitarias con `unittest` para comprobar los casos habituales, las entradas límite y los argumentos de tipo incorrecto.

## Requisitos

- Python 3.10 o superior.
- No necesitamos instalar paquetes externos: utilizamos `unicodedata` y `unittest`, incluidos en la biblioteca estándar.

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
│   ├── capturas del desarrollo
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
.venv\\Scripts\\Activate.ps1
python -m src.main
```

Para iniciar la aplicación, nos situamos en la raíz del proyecto y ejecutamos los comandos del sistema operativo correspondiente. Después introducimos las frases que queremos comprobar y escribimos `salir` para finalizar.

## Ejecutar las pruebas

Desde el directorio raíz ejecutamos:

```bash
python -m unittest discover -v
```

Hemos ejecutado nueve métodos de prueba y todos han finalizado correctamente (`OK`). En las evidencias incluimos la salida registrada y las capturas tomadas durante la ejecución en Kali Linux.

## Criterios de diseño

- Hemos separado la lógica de la aplicación y la interfaz de consola.
- Hemos protegido la ejecución de `main.py` para que importar el módulo desde los tests no inicie el diálogo por teclado.
- Hemos validado que el argumento sea de tipo `str` y lanzamos `TypeError` cuando recibimos otro tipo.
- Hemos considerado palíndroma una cadena vacía o formada únicamente por caracteres que se ignoran.
- Hemos conservado la `ñ` para no confundirla con la `n`.

## Repositorio público

Hemos publicado el proyecto en el siguiente repositorio:

https://github.com/angelbarba24/PPS_Unidad1_Testing_Python

## Licencia

Hemos incluido la licencia MIT en el fichero `LICENSE`.
