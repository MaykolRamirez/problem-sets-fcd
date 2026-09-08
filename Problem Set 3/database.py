# ============================================================
# 1. IMPORTACIÓN DE LIBRERÍAS Y CONFIGURACIÓN
# ============================================================

import os
import sqlite3

from typing import Optional


# Ruta de la base de datos
DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "biblioteca.db"
)

print("Ruta de la base de datos:")
print(DB_PATH)


# ============================================================
# 2. CONEXIÓN
# ============================================================

def get_connection(
    db_path: str = DB_PATH
) -> sqlite3.Connection:

    """Abre la conexión a la base de datos."""

    conn = sqlite3.connect(db_path)

    # Activar claves foráneas
    conn.execute("PRAGMA foreign_keys = ON;")

    # Permitir acceder a las columnas por nombre
    conn.row_factory = sqlite3.Row

    return conn


# ============================================================
# 3. ESQUEMA DE LA BASE DE DATOS
# ============================================================

SCHEMA = """

-- ------------------------------------------------------------
-- TABLA AUTOR
-- ------------------------------------------------------------

CREATE TABLE IF NOT EXISTS Autor (

    IDAutor INTEGER PRIMARY KEY AUTOINCREMENT,

    Nombre TEXT NOT NULL,

    Apellido TEXT NOT NULL,

    Fecha_nacimiento DATE,

    UNIQUE (
        Nombre,
        Apellido,
        Fecha_nacimiento
    )
);


-- ------------------------------------------------------------
-- TABLA LIBRO
-- ------------------------------------------------------------

CREATE TABLE IF NOT EXISTS Libro (

    IDLibro INTEGER PRIMARY KEY AUTOINCREMENT,

    ISBN TEXT NOT NULL UNIQUE,

    Titulo TEXT NOT NULL,

    Anio_publicacion INTEGER
        CHECK (Anio_publicacion > 0),

    cantidad_disponible INTEGER NOT NULL
        DEFAULT 0
        CHECK (cantidad_disponible >= 0),

    AutorID INTEGER NOT NULL,

    FOREIGN KEY (AutorID)
        REFERENCES Autor(IDAutor)

        ON DELETE RESTRICT

        ON UPDATE CASCADE
);


-- ------------------------------------------------------------
-- TABLA USUARIO
-- ------------------------------------------------------------

CREATE TABLE IF NOT EXISTS Usuario (

    IDUsuario INTEGER PRIMARY KEY AUTOINCREMENT,

    DNI TEXT NOT NULL UNIQUE

        CHECK (
            length(DNI) = 8
            AND DNI GLOB
            '[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]'
        ),

    Nombre TEXT NOT NULL,

    Apellido TEXT NOT NULL,

    email TEXT NOT NULL,

    telefono TEXT,

    fecha_membresia DATE NOT NULL
        DEFAULT (date('now'))
);


-- ------------------------------------------------------------
-- TRIGGER: VALIDAR AÑO DE PUBLICACIÓN AL INSERTAR
-- ------------------------------------------------------------

CREATE TRIGGER IF NOT EXISTS
trg_libro_anio_valido_insert

BEFORE INSERT ON Libro

WHEN NEW.Anio_publicacion >
     CAST(strftime('%Y', 'now') AS INTEGER)

BEGIN

    SELECT RAISE(
        ABORT,
        'Anio_publicacion no puede ser mayor al anio actual'
    );

END;


-- ------------------------------------------------------------
-- TRIGGER: VALIDAR AÑO DE PUBLICACIÓN AL ACTUALIZAR
-- ------------------------------------------------------------

CREATE TRIGGER IF NOT EXISTS
trg_libro_anio_valido_update

BEFORE UPDATE ON Libro

WHEN NEW.Anio_publicacion >
     CAST(strftime('%Y', 'now') AS INTEGER)

BEGIN

    SELECT RAISE(
        ABORT,
        'Anio_publicacion no puede ser mayor al anio actual'
    );

END;


-- ------------------------------------------------------------
-- VISTA DEL CATÁLOGO
-- ------------------------------------------------------------

CREATE VIEW IF NOT EXISTS CatalogoView AS

SELECT

    L.IDLibro,

    L.ISBN,

    L.Titulo,

    L.Anio_publicacion,

    L.cantidad_disponible,

    A.IDAutor,

    A.Nombre AS AutorNombre,

    A.Apellido AS AutorApellido

FROM Libro L

JOIN Autor A
    ON L.AutorID = A.IDAutor;

"""


# ============================================================
# 4. CREAR TABLAS
# ============================================================

def crear_tablas(
    db_path: str = DB_PATH
) -> None:

    """Crea tablas, triggers y vista."""

    conn = get_connection(db_path)

    try:

        conn.executescript(SCHEMA)

        conn.commit()

        print("Tablas creadas correctamente.")

    finally:

        conn.close()


# Ejecutar creación de la base de datos

crear_tablas()


# ============================================================
# 5. OBTENER LIBRO POR ISBN
# ============================================================

def obtener_libro_por_isbn(
    conn: sqlite3.Connection,
    isbn: str
) -> Optional[sqlite3.Row]:

    cur = conn.execute(
        """
        SELECT
            IDLibro,
            cantidad_disponible
        FROM Libro
        WHERE ISBN = ?
        """,
        (isbn,)
    )

    return cur.fetchone()


# ============================================================
# 6. ACTUALIZAR STOCK DE UN LIBRO
# ============================================================

def actualizar_stock_libro(
    conn: sqlite3.Connection,
    id_libro: int,
    nueva_cantidad: int
) -> None:

    conn.execute(
        """
        UPDATE Libro
        SET cantidad_disponible = ?
        WHERE IDLibro = ?
        """,
        (
            nueva_cantidad,
            id_libro
        )
    )


# ============================================================
# 7. OBTENER AUTORES
# ============================================================

def obtener_autores(
    conn: sqlite3.Connection
) -> list[sqlite3.Row]:

    cur = conn.execute(
        """
        SELECT
            IDAutor,
            Nombre,
            Apellido
        FROM Autor
        """
    )

    return cur.fetchall()


# ============================================================
# 8. INSERTAR AUTOR
# ============================================================

def insertar_autor(
    conn: sqlite3.Connection,
    nombre: str,
    apellido: str,
    fecha_nacimiento: Optional[str]
) -> int:

    cur = conn.execute(
        """
        INSERT INTO Autor (
            Nombre,
            Apellido,
            Fecha_nacimiento
        )
        VALUES (?, ?, ?)
        """,
        (
            nombre,
            apellido,
            fecha_nacimiento
        )
    )

    return cur.lastrowid


# ============================================================
# 9. INSERTAR LIBRO
# ============================================================

def insertar_libro(
    conn: sqlite3.Connection,
    isbn: str,
    titulo: str,
    anio_publicacion: int,
    cantidad: int,
    autor_id: int
) -> int:

    cur = conn.execute(
        """
        INSERT INTO Libro (
            ISBN,
            Titulo,
            Anio_publicacion,
            cantidad_disponible,
            AutorID
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            isbn,
            titulo,
            anio_publicacion,
            cantidad,
            autor_id
        )
    )

    return cur.lastrowid


# ============================================================
# 10. OBTENER CATÁLOGO
# ============================================================

def obtener_catalogo(
    conn: sqlite3.Connection
) -> list[sqlite3.Row]:

    cur = conn.execute(
        """
        SELECT *
        FROM CatalogoView
        """
    )

    return cur.fetchall()


# ============================================================
# 11. INSERTAR USUARIO
# ============================================================

def insertar_usuario(
    conn: sqlite3.Connection,
    dni: str,
    nombre: str,
    apellido: str,
    email: str,
    telefono: Optional[str],
    fecha_membresia: Optional[str]
) -> int:

    """Inserta un usuario en la base de datos."""

    if fecha_membresia:

        cur = conn.execute(
            """
            INSERT INTO Usuario (
                DNI,
                Nombre,
                Apellido,
                email,
                telefono,
                fecha_membresia
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                dni,
                nombre,
                apellido,
                email,
                telefono,
                fecha_membresia
            )
        )

    else:

        cur = conn.execute(
            """
            INSERT INTO Usuario (
                DNI,
                Nombre,
                Apellido,
                email,
                telefono
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                dni,
                nombre,
                apellido,
                email,
                telefono
            )
        )

    return cur.lastrowid

if __name__ == "__main__":
    crear_tablas()
    print(f"Tablas creadas correctamente en {DB_PATH}")