# Mi Blog — Proyecto final del curso de Python

Blog web desarrollado con **Django** como entrega final del curso de Python. Cualquier visitante puede leer y buscar publicaciones; las personas registradas pueden escribir sus propios posts con imagen, editarlos, eliminarlos y personalizar su perfil.

## Tecnologías

- Python 3.10 o superior
- Django 5.2
- Pillow (manejo de imágenes)
- python-decouple (variables de entorno)
- SQLite (base de datos)
- Bootstrap 5 (diseño, incluido en `posts/static/`)

## Funcionalidades principales

**Publicaciones (desde la interfaz web)**
- Listado de posts con imagen, autor y fecha.
- Detalle de cada post.
- Crear, editar y eliminar posts (solo usuarios logueados; cada persona solo puede editar o eliminar **sus** posts).
- Imagen opcional por post: si un post no tiene imagen, se muestra un recuadro "Sin imagen" y la página no se rompe.
- Estado *Borrador* / *Publicado*: los borradores solo los ve su autor.

**Usuarios**
- Registro (con email obligatorio y sin repetir), inicio y cierre de sesión.
- Perfil con imagen (avatar), biografía, sitio web y lista de "Mis posts".
- Edición del perfil.
- El menú cambia según el visitante sea anónimo o tenga sesión iniciada.

**Rutas protegidas**
- Crear, editar y eliminar posts, ver y editar el perfil están protegidas en la view con `@login_required`. Si un visitante anónimo intenta entrar, se lo redirige al login y, después de iniciar sesión, vuelve a la página que quería ver.

**Búsqueda**
- Buscador por título o contenido (no distingue mayúsculas). Si no hay coincidencias, muestra un aviso.

## Estructura del proyecto

```
blog/
├── blog_project/        # Configuración general (settings.py, urls.py)
├── posts/               # App de publicaciones: modelo Post, CRUD, búsqueda
│   ├── templates/posts/ # base.html, listado, detalle, formulario, confirmar borrado
│   └── static/posts/    # CSS propio y Bootstrap
├── accounts/            # App de usuarios: registro, login/logout, perfil
│   └── templates/accounts/
├── manage.py
├── requirements.txt
├── .env.example         # Modelo del archivo .env (sin datos reales)
└── .gitignore
```

## Instalación y ejecución local

> Los comandos están para Windows y para macOS/Linux cuando cambian.

### 1. Clonar el repositorio

```bash
git clone https://github.com/USUARIO/NOMBRE-DEL-REPO.git
cd NOMBRE-DEL-REPO
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv venv
```

Activarlo:

- **Windows (PowerShell o CMD):** `venv\Scripts\activate`
- **macOS / Linux:** `source venv/bin/activate`

Cuando está activo, la terminal muestra `(venv)` al principio de la línea.

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Crear el archivo `.env`

El proyecto lee la clave secreta desde un archivo `.env` que **no** está en el repositorio. Copiá el modelo:

- **Windows:** `copy .env.example .env`
- **macOS / Linux:** `cp .env.example .env`

Después abrí `.env` y reemplazá el valor de `SECRET_KEY` por una clave propia. Podés generar una con:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Aplicar las migraciones

Crea la base de datos `db.sqlite3` con todas las tablas:

```bash
python manage.py migrate
```

### 6. (Opcional) Crear un superusuario para el panel de administración

```bash
python manage.py createsuperuser
```

El panel queda en http://127.0.0.1:8000/admin/

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Abrí http://127.0.0.1:8000/ en el navegador.

## Cómo probar el proyecto desde cero

El repositorio **no** incluye `db.sqlite3` ni la carpeta `media/` (están en `.gitignore`), así que el blog arranca vacío. Para probarlo:

1. Entrá a **Registrarse** y creá una cuenta. Quedás logueado automáticamente.
2. Usá **Nuevo post** para crear un post con imagen y otro sin imagen.
3. Abrí un post y probá **Editar** y **Eliminar**.
4. Probá el **buscador** con una palabra que exista y con una que no.
5. Entrá a **Mi perfil → Editar perfil** y subí una imagen de perfil.
6. **Cerrá sesión** e intentá abrir http://127.0.0.1:8000/posts/crear/ : el sitio te manda al login.

Las imágenes subidas se guardan en la carpeta `media/` (se crea sola).

## Tests automáticos

```bash
python manage.py test
```

Comprueban el CRUD, la carga de imágenes, la búsqueda, el registro, login/logout y que las rutas protegidas redirijan al login.

## Rutas principales

| Ruta | Qué hace | ¿Requiere login? |
|---|---|---|
| `/` | Listado y búsqueda (`?q=texto`) | No |
| `/posts/<slug>/` | Detalle de un post | No |
| `/posts/crear/` | Crear post | Sí |
| `/posts/<slug>/editar/` | Editar post propio | Sí |
| `/posts/<slug>/eliminar/` | Eliminar post propio | Sí |
| `/accounts/registro/` | Registro | No |
| `/accounts/login/` | Iniciar sesión | No |
| `/accounts/logout/` | Cerrar sesión (botón del menú) | — |
| `/accounts/perfil/` | Ver perfil | Sí |
| `/accounts/perfil/editar/` | Editar perfil | Sí |
| `/admin/` | Panel de administración | Superusuario |

## Autora

**Yazmin Trucido** — Diplomatura en Data Science, curso de Python.
GitHub: [@YazminTrucido](https://github.com/YazminTrucido)

Para este proyecto se trabajó con un asistente de IA (Claude) como apoyo.