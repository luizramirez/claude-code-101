# Hoja de comandos

## Dentro de Claude Code

| Comando | Qué hace |
| --- | --- |
| `/help` | Muestra la ayuda y los comandos disponibles |
| `/init` | Crea un borrador de `CLAUDE.md` con lo que encuentra en el proyecto |
| `/clear` | Empieza una conversación nueva |
| `/compact` | Resume la conversación para liberar espacio |
| `/model` | Cambia de modelo |

## En la terminal

| Comando | Qué hace |
| --- | --- |
| `claude` | Abre Claude Code en la carpeta actual |
| `claude --version` | Muestra la versión instalada |
| `claude doctor` | Revisa la instalación y muestra problemas |
| `claude logout` / `claude login` | Cambia de cuenta |

## Git para revisar y deshacer

| Comando | Qué hace |
| --- | --- |
| `git status` | Muestra qué archivos cambiaron |
| `git diff` | Muestra las líneas que cambiaron |
| `git restore <archivo>` | Descarta los cambios de un archivo |

## Pruebas de la práctica

```bash
python3 -m pytest practica/
```
