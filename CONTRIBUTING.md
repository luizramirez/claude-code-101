# Cómo contribuir y sugerir cambios

Gracias por querer mejorar el curso. Hay tres formas de participar.

## 1. Sugerir una idea (lo más fácil)

Abre un *issue* con la plantilla **Sugerencia**. Un issue es una página de GitHub donde se conversa sobre un tema. No necesitas saber programar.

Escribe:
- Qué parte del curso mejorarías.
- Por qué.
- Un ejemplo concreto, si lo tienes.

## 2. Proponer un cambio al material

1. Crea una rama nueva: `git switch -c mi-cambio`.
2. Haz el cambio en un archivo a la vez.
3. Corre las pruebas: `python3 -m pytest practica/`.
4. Haz un commit con un mensaje que diga qué cambió y por qué.
5. Abre un *pull request* (solicitud de cambio) y explica el motivo.

Si usas Claude Code para el cambio, pide que muestre el `git diff` antes de hacer el commit. Revisa el cambio tú mismo antes de enviarlo.

## 3. Reportar un error

Abre un issue con la plantilla **Error** y pega el mensaje completo.

## Normas

- Un cambio por pull request.
- No incluyas claves, contraseñas, correos personales ni datos de participantes.
- Si cambias un paso de instalación, enlaza la fuente oficial.
