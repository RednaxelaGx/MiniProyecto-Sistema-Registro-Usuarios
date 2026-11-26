# MiniProyecto: Sistema de Registro y Gestión de Usuarios

Sistema básico de registro de usuarios hecho en Python con Flask y SQLite. Permite registrar usuarios desde un formulario, guardarlos en una base de datos y consultarlos en una lista.

## Qué incluye

- **Formulario de registro** con nombre, correo y contraseña.
- **Almacenamiento en SQLite** (`usuarios.db`, se crea sola al ejecutar). Las contraseñas se guardan con hash, ya que si se guardaran en texto plano cualquiera que abriera la base podría verlas.
- **Vista de usuarios registrados** en la ruta `/usuarios`, del más reciente al más antiguo.
- **Validaciones**: nombre de mínimo 3 caracteres, correo con formato válido, contraseña de mínimo 6 caracteres y correo único, para que no se guarden datos incorrectos ni repetidos.

## Cómo ejecutarlo

```
python -m pip install -r requirements.txt
python "MiniProyecto Sistema de Registro y Gestión de Usuarios.py"
```

Después se abre http://127.0.0.1:5000 en el navegador.

Se recomienda usar `python -m pip` y no solo `pip`, ya que si hay varias versiones de Python instaladas, Flask puede quedar en una distinta a la que ejecuta el programa y aparece el error `No module named 'flask'`.

## Estructura

```
MiniProyecto Sistema de Registro y Gestión de Usuarios.py   # todo el sistema
requirements.txt                                           # dependencias
capturas/                                                  # evidencias de funcionamiento
```

## Rutas

| Ruta | Qué hace |
|------|----------|
| `/` | Muestra el formulario y, al enviarlo, valida y guarda el usuario |
| `/usuarios` | Muestra la lista de usuarios registrados |

## Nota

La clave `secret_key` del código es solo para el proyecto escolar, por lo cual si se usara en un sitio real habría que cambiarla por una privada.
