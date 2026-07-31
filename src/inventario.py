# Importamos la librería sqlite3 para trabajar con bases de datos SQLite
import sqlite3

# Función que crea la base de datos y la tabla si no existen 
def crear_base_datos():
    # Nos conectamos a la base de datos (si no existe, se crea) 
    conexion = sqlite3.connect("productos.db")
    cursor = conexion.cursor()

    # Creamos la tabla de productos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL
        )
    """)

    # Guardamos los cambios y cerramos la conexión
    conexion.commit()
    conexion.close()

def agregar_producto():
    # Conectar a la base de datos
    conexion = sqlite3.connect("productos.db")
    cursor = conexion.cursor()

    # Pedir los datos al usuario
    nombre = input("Ingrese el nombre del producto: ")
    cantidad = int(input("Ingrese la cantidad: "))
    precio = float(input("Ingrese el precio: "))

    # Insertar los datos en la tabla
    cursor.execute("""  
        INSERT INTO productos(nombre, cantidad, precio)
        VALUES (?, ?, ?)
    """, (nombre, cantidad, precio))
    
    # Guardar cambios y cerrar conexión
    conexion.commit()
    conexion.close()

    print("\n✅ Producto agregado correctamente.")

def mostrar_productos():
    # Conectar a la base de datos
    conexion = sqlite3.connect("productos.db")
    cursor = conexion.cursor()

    # Obtener todos los productos
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    if len(productos) == 0:
        print("\n⚠️ No hay productos registrados.")
    else:
        print("\n--- LISTA DE PRODUCTOS ---")
        for producto in productos:
            print(f"ID: {producto[0]}")
            print(f"Nombre: {producto[1]}")
            print(f"Cantidad: {producto[2]}")
            print(f"Precio: ${producto[3]}")
            print("----------------------")

    conexion.close()

# Menú interactivo principal
def menu():
    crear_base_datos()
    while True:
        print("\n=== SISTEMA DE GESTIÓN DE INVENTARIO ===")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    menu()
