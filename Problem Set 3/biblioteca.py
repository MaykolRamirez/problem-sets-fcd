import re
import sqlite3
import unicodedata
from typing import Optional

import database


# normalizar texto
def normalizar(texto: str) -> str:
    texto = texto.strip().lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(
        c for c in texto
        if not unicodedata.combining(c)
    )
    return texto


# Ejercicio 2: Añadir libros/inventario nuevos
def agregar_libro(
    isbn: str,
    titulo: str,
    anio_publicacion: int,
    cantidad_nueva: int,
    autor_nombre: str,
    autor_apellido: str,
    autor_fecha_nacimiento: Optional[str] = None,
    conn: Optional[sqlite3.Connection] = None,
) -> None:

    if cantidad_nueva < 1:
        raise ValueError(
            "Debes agregar al menos 1 copia al registrar un libro."
        )

    own_conn = conn is None

    conn = conn or database.get_connection()

    try:

        try:

            # 1. ¿El libro ya existe (por ISBN)?
            libro_existente = database.obtener_libro_por_isbn(
                conn,
                isbn
            )

            if libro_existente:

                nueva_cantidad = (
                    libro_existente["cantidad_disponible"]
                    + cantidad_nueva
                )

                database.actualizar_stock_libro(
                    conn,
                    libro_existente["IDLibro"],
                    nueva_cantidad
                )

                conn.commit()

                print(
                    f"El libro con ISBN {isbn} ya existía. "
                    f"Se sumaron {cantidad_nueva} copia(s). "
                    f"Stock actual: {nueva_cantidad}."
                )

                return

            # 2. El libro no existe -> ¿el autor ya existe?
            nombre_norm = normalizar(autor_nombre)
            apellido_norm = normalizar(autor_apellido)

            autor_id = None

            for row in database.obtener_autores(conn):

                if (
                    normalizar(row["Nombre"]) == nombre_norm
                    and
                    normalizar(row["Apellido"]) == apellido_norm
                ):

                    autor_id = row["IDAutor"]

                    break

            if autor_id is None:

                autor_id = database.insertar_autor(
                    conn,
                    autor_nombre,
                    autor_apellido,
                    autor_fecha_nacimiento
                )

                print(
                    f"Autor nuevo registrado: "
                    f"{autor_nombre} {autor_apellido} "
                    f"(ID {autor_id})."
                )

            # 3. Insertar el libro nuevo
            database.insertar_libro(
                conn,
                isbn,
                titulo,
                anio_publicacion,
                cantidad_nueva,
                autor_id
            )

            conn.commit()

            print(
                f"Libro nuevo registrado: '{titulo}' "
                f"(ISBN {isbn}), "
                f"{cantidad_nueva} copia(s)."
            )

        except Exception:

            conn.rollback()

            raise

    finally:

        if own_conn:
            conn.close()


# Ejercicio 3: Consultar el catálogo de libros
def buscar_catalogo(
    termino: str,
    conn: Optional[sqlite3.Connection] = None
) -> list[dict]:

    own_conn = conn is None

    conn = conn or database.get_connection()

    try:

        termino_norm = normalizar(termino)

        resultados = []

        for row in database.obtener_catalogo(conn):

            titulo_norm = normalizar(
                row["Titulo"]
            )

            autor_norm = normalizar(
                f"{row['AutorNombre']} "
                f"{row['AutorApellido']}"
            )

            if (
                termino_norm in titulo_norm
                or
                termino_norm in autor_norm
            ):

                resultados.append(
                    {
                        "autor": (
                            f"{row['AutorNombre']} "
                            f"{row['AutorApellido']}"
                        ),
                        "titulo": row["Titulo"],
                        "cantidad_disponible": (
                            row["cantidad_disponible"]
                        ),
                    }
                )

        if not resultados:

            print(
                f"No se encontraron resultados "
                f"para '{termino}'."
            )

        else:

            print(
                f"Resultados para '{termino}':"
            )

            for r in resultados:

                print(
                    f"  Autor: {r['autor']} | "
                    f"Título: {r['titulo']} | "
                    f"Disponibles: "
                    f"{r['cantidad_disponible']}"
                )

        return resultados

    finally:

        if own_conn:
            conn.close()


# Ejercicio 4: Crear usuarios
DNI_PATTERN = re.compile(
    r"^\d{8}$"
)


def crear_usuario(
    dni: str,
    nombre: str,
    apellido: str,
    email: str,
    telefono: Optional[str] = None,
    fecha_membresia: Optional[str] = None,
    conn: Optional[sqlite3.Connection] = None,
) -> Optional[int]:

    if not DNI_PATTERN.match(dni):

        raise ValueError(
            "El DNI debe tener exactamente "
            "8 caracteres numéricos."
        )

    own_conn = conn is None

    conn = conn or database.get_connection()

    try:

        try:

            nuevo_id = database.insertar_usuario(
                conn,
                dni,
                nombre,
                apellido,
                email,
                telefono,
                fecha_membresia
            )

            conn.commit()

            print(
                f"Usuario '{nombre} {apellido}' "
                f"creado con ID {nuevo_id}."
            )

            return nuevo_id

        except sqlite3.IntegrityError as e:

            conn.rollback()

            print(
                f"No se pudo crear el usuario: "
                f"ya existe un usuario con DNI {dni}. "
                f"({e})"
            )

            return None

    finally:

        if own_conn:
            conn.close()

