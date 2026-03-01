# Analizador de Texto

Herramienta en Python que analiza un texto y genera un reporte con métricas y validaciones. Utiliza estructuras básicas: strings, sets, dicts, excepciones, funciones y clases (OOP).

## Requisitos

- Python 3.12+ (recomendado)

No se usan librerías externas de NLP; solo biblioteca estándar de Python.

## Instalación

Clonar o descargar el repositorio. No hay dependencias externas que instalar.

## Ejecución

Desde la raíz del proyecto:

```bash
python analizador.py
```

En Windows, si `python` no está en el PATH, use:

```bash
py analizador.py
```

El programa ofrece:

1. **Modo archivo**: ingrese la ruta de un archivo `.txt`.
2. **Modo consola**: pegue el texto y en una línea aparte escriba `END` para terminar.

Tras el reporte, puede hacer consultas escribiendo una palabra (o `exit` para salir).

## Pruebas

Ejecutar las pruebas mínimas (normalización, tokenización, conteo):

```bash
python -m unittest test_analizador -v
```

En Windows: `py -m unittest test_analizador -v`

O con pytest si lo tiene instalado: `pytest test_analizador.py -v`

## Estructura

- `analizador.py`: módulo principal (funciones `normalize_text`, `tokenize` y clase `TextAnalyzer`).
- `test_analizador.py`: pruebas unitarias.
