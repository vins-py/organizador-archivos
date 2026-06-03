# Organizador Automático de Archivos con Python

Este proyecto organiza archivos automáticamente según su tipo.

El programa revisa los archivos de una carpeta y los mueve a carpetas como PDFs, Excel, Word, Imágenes, Videos, Música, Comprimidos, Textos y Otros.

## Funciones principales

- Detecta la extensión de cada archivo.
- Crea carpetas automáticamente.
- Mueve archivos a su carpeta correspondiente.
- Evita mover el propio archivo del programa.
- Evita sobrescribir archivos con el mismo nombre.
- Incluye modo prueba para revisar antes de mover archivos reales.
- Muestra un resumen final de archivos procesados.

## Tipos de archivos soportados

- PDF
- Excel
- Word
- PowerPoint
- Imágenes
- Videos
- Música
- Archivos comprimidos
- Textos
- Otros

## Cómo usarlo

1. Coloca `organizador.py` dentro de la carpeta que quieres organizar.
2. Si quieres probar sin mover archivos, cambia:

```python
MODO_PRUEBA = True
