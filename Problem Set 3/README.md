# 📚 Biblioteca — Sistema de Gestión de Libros y Usuarios

Un sistema de biblioteca ligero, hecho en **Python + SQLite**, que registra libros, autores y usuarios sin necesidad de instalar ni configurar ningún servidor de base de datos. Se abre, se corre, y en 30 segundos ya estás agregando libros desde la terminal.


## 📁 Estructura del proyecto

```text
Problem Set 3/
│
├── biblioteca.db     ← se genera solo
├── database.py        ← conexión y todo el SQL
├── biblioteca.py       ← lógica de la aplicación
├── menu.py             ← programa principal: menú interactivo
└── README.md
```

## Descripción de los archivos

| Archivo | Qué hace |
|---|---|
| `biblioteca.db` | Base de datos SQLite donde se almacenan autores, libros y usuarios. |
| `database.py` | Gestiona la conexión, crea tablas, triggers y la vista del catálogo, y expone las funciones para operar sobre la base de datos. |
| `biblioteca.py` | Contiene la lógica principal: agregar libros/inventario, consultar el catálogo, crear usuarios. |
| `menu.py` | Archivo principal del programa. Muestra el menú interactivo y ejecuta las operaciones. |

## ¿Cómo funciona?

El sistema separa tres responsabilidades: la interacción con el usuario, la lógica de la aplicación, y el acceso a la base de datos.

```text
                    ┌──────────────┐
                    │   menu.py    │
                    │   Archivo    │
                    │  principal   │
                    └──────┬───────┘
                           │
                           ▼
                 ┌──────────────────┐
                 │  biblioteca.py   │
                 │  Lógica de la    │
                 │   aplicación     │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │   database.py    │
                 │  Acceso a SQLite │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │  biblioteca.db   │
                 │  Base de datos   │
                 └──────────────────┘
```

`menu.py` llama a las funciones de `biblioteca.py`, y `biblioteca.py` llama a las funciones de `database.py` para hablar con `biblioteca.db`. Ningún archivo se salta capas: el menú nunca toca SQL directamente, y la lógica de negocio nunca abre la conexión por su cuenta.

## Funcionalidades

### 1. Agregar libros e inventario

Permite registrar un libro nuevo indicando:

- ISBN
- Título
- Año de publicación
- Cantidad disponible
- Nombre del autor
- Apellido del autor
- Fecha de nacimiento del autor

Si el ISBN ya existe en la base de datos, el sistema **no crea un libro nuevo**: en su lugar, incrementa la cantidad disponible del libro existente. También revisa si el autor ya está registrado, ignorando diferencias de mayúsculas, minúsculas y acentos, para no duplicarlo.

### 2. Consultar catálogo

Permite buscar libros mediante un término de búsqueda, sobre:

- Título del libro
- Nombre del autor
- Apellido del autor

La búsqueda no distingue mayúsculas/minúsculas ni acentos. Los resultados muestran autor, título y cantidad disponible.

### 3. Crear usuarios

Permite registrar nuevos usuarios con:

- DNI
- Nombre
- Apellido
- Correo electrónico
- Teléfono
- Fecha de membresía

El sistema valida que el DNI tenga exactamente 8 caracteres numéricos y evita registrar dos usuarios con el mismo DNI.

### 4. Administrar préstamos *(diseño, no implementado)*

Esta parte del sistema queda descrita pero **no fue implementada** en el código. Se documenta acá el diseño para una futura extensión.

**Nueva tabla necesaria:**

```text
Prestamo(
    IDPrestamo        PK,
    IDUsuario         FK -> Usuario,
    IDLibro           FK -> Libro,
    fecha_prestamo    DATE,
    fecha_devolucion  DATE NULL   -- NULL mientras el libro no se devuelve
)
```

Un préstamo se considera "activo" mientras `fecha_devolucion` sea `NULL`.

**Reglas a validar antes de registrar un préstamo:**

- **Disponibilidad**: el libro debe tener `cantidad_disponible > 0`.
- **Límite de 3 libros por usuario**: contar los préstamos activos del usuario y rechazar el préstamo si ya tiene 3. Esto se puede reforzar con un trigger `BEFORE INSERT` en `Prestamo` que aborte si se supera el límite.
- **Actualizar stock**: al prestar, decrementar `cantidad_disponible` en 1; al devolver (`UPDATE fecha_devolucion`), incrementarlo de nuevo.

**Por qué hace falta una transacción:**

Verificar disponibilidad, insertar el préstamo y actualizar el stock son operaciones que deben ocurrir juntas o no ocurrir. Sin una transacción explícita, dos usuarios podrían pedir el último ejemplar casi al mismo tiempo y ambos verían `cantidad_disponible > 0` antes de que se registre ningún decremento, dejando el stock en negativo. Envolver los tres pasos en una sola transacción evita esa condición de carrera:

```sql
BEGIN TRANSACTION;
  -- 1. Verificar cantidad_disponible > 0
  -- 2. Verificar que el usuario tenga menos de 3 préstamos activos
  -- 3. INSERT INTO Prestamo (...)
  -- 4. UPDATE Libro SET cantidad_disponible = cantidad_disponible - 1 ...
COMMIT;  -- o ROLLBACK si algo falla o viola un CHECK
```
## Pruébalo

```bash
python menu.py
```

Eso es todo. `menu.py` crea la base de datos automáticamente si no existe y te muestra un menú interactivo para empezar a jugar con el catálogo.

## Uso

Al ejecutar `menu.py` verás un menú desde el cual elegir la operación:

```text
1. Agregar libro
2. Consultar catálogo
3. Crear usuario
4. Salir
```

Elige la opción correspondiente y sigue las instrucciones en pantalla. Es un buen punto de partida para, más adelante, sumar la gestión de préstamos descrita arriba.
