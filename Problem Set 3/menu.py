from database import crear_tablas, get_connection
from biblioteca import agregar_libro, buscar_catalogo, crear_usuario
 
MENU = """
==== Sistema de Biblioteca ====
1. Añadir libro / inventario nuevo
2. Consultar catálogo (por título y/o autor)
3. Crear usuario(a)
4. Salir
================================
"""
 
 
def menu_agregar_libro(conn):
    print("\n-- Añadir libro --")
    isbn = input("ISBN: ").strip()
    titulo = input("Título: ").strip()
    anio = input("Año de publicación: ").strip()
    cantidad = input("Cantidad de copias a agregar: ").strip()
    autor_nombre = input("Nombre del autor: ").strip()
    autor_apellido = input("Apellido del autor: ").strip()
    fecha_nac = input("Fecha de nacimiento del autor (YYYY-MM-DD, opcional): ").strip() or None
 
    try:
        agregar_libro(
            isbn=isbn,
            titulo=titulo,
            anio_publicacion=int(anio),
            cantidad_nueva=int(cantidad),
            autor_nombre=autor_nombre,
            autor_apellido=autor_apellido,
            autor_fecha_nacimiento=fecha_nac,
            conn=conn,
        )
    except (ValueError, Exception) as e:
        print(f"Error al agregar el libro: {e}")
 
 
def menu_buscar_catalogo(conn):
    print("\n-- Consultar catálogo --")
    termino = input("Buscar por título o autor: ").strip()
    buscar_catalogo(termino, conn=conn)
 
 
def menu_crear_usuario(conn):
    print("\n-- Crear usuario --")
    dni = input("DNI: ").strip()
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    email = input("Email: ").strip()
    telefono = input("Teléfono: ").strip() or None
 
    try:
        crear_usuario(dni, nombre, apellido, email, telefono, conn=conn)
    except ValueError as e:
        print(f"Error: {e}")
 
 
def main():
    crear_tablas()
    conn = get_connection()
 
    acciones = {
        "1": menu_agregar_libro,
        "2": menu_buscar_catalogo,
        "3": menu_crear_usuario,
    }
 
    while True:
        print(MENU)
        opcion = input("Elige una opción: ").strip()
 
        if opcion == "4":
            print("¡Hasta luego!")
            break
        elif opcion in acciones:
            acciones[opcion](conn)
        else:
            print("Opción inválida, intenta de nuevo.")
 
    conn.close()
 
 
if __name__ == "__main__":
    main()