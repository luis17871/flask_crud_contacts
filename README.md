# Mini CRUD en Python (Flask + SQLAlchemy)

Aplicación mínima de contactos (Create/Read/Update/Delete) usando **Flask** y **SQLAlchemy**.
Por defecto usa **SQLite**; opcionalmente puede usar **MySQL/MariaDB** mediante el driver `pymysql`.

## Requisitos
- Python 3.10+
- Pip / venv
- (Opcional) MySQL/MariaDB si desea usarlo en producción

## Instalación rápida (SQLite)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export FLASK_APP=app.py  # Windows PowerShell: $env:FLASK_APP="app.py"
flask db-init     # crea la base y tabla
flask run         # http://127.0.0.1:5000
```

## Usar MySQL
1. Instale driver: `pip install pymysql`.
2. Configure la variable de entorno `DATABASE_URL`:
   - `export DATABASE_URL="mysql+pymysql://usuario:password@host:3306/demo_flask_crud?charset=utf8mb4"`
3. Ejecute `flask db-init` y `flask run` como arriba.

## Estructura
- `app.py` : aplicación Flask y rutas CRUD
- `models.py` : modelo `Contact` y `db` (SQLAlchemy)
- `config.py` : configuración (lee `DATABASE_URL`)
- `templates/` : HTML con Bootstrap
- `static/` : estilos mínimos
- `requirements.txt` : dependencias

## Notas de seguridad
- Validación básica en servidor.
- Uso de consultas parametrizadas (implícito en SQLAlchemy).
- Token CSRF simple en formularios con sesión.
- Sanitización de salida mediante Jinja2 (autoescape).

## Comandos Flask (CLI)
- `flask db-init` : crea la base y la tabla si no existen.
- `flask create-demo` : inserta registros de ejemplo.

