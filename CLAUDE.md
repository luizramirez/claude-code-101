# Reglas para Claude en este repositorio

Este archivo guía a Claude Code cuando trabaja en este proyecto. Es también un ejemplo del curso: cada regla debe poder explicarse en una frase.

## Idioma y tono

- Responde en español, en frases cortas y palabras simples.
- Define un término técnico la primera vez que aparece.

## Cómo trabajar

- Antes de cambiar archivos, explica en tres pasos qué vas a hacer y espera confirmación si el cambio afecta a más de un archivo.
- Haz un cambio pequeño a la vez. Corre las pruebas después de cada cambio.
- No borres archivos del material del curso sin preguntar.
- Si una prueba falla, muestra el error completo antes de intentar corregirlo.

## Práctica (`practica/`)

- La carpeta `practica/` contiene un error a propósito para el ejercicio en vivo. No lo corrijas si el usuario solo pide explicarlo.
- Corre las pruebas con `python3 -m pytest practica/` (requiere `pytest`).

## Lo que no se toca sin pedirlo

- `docs/agenda.md`: es el programa aprobado del curso.
- Cualquier dato personal, correo o clave de API: no los escribas en ningún archivo de este repositorio.
