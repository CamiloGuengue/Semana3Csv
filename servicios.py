import csv
import os

def agregar_producto(inventario,nombre,precio,cantidad):
    producto = {"nombre":nombre, "precio":precio,"cantidad":cantidad}
    inventario.append(producto)
"""
agrega productos al inventario, 
recibe 4 parametros, el inventario de referencia, el nombre del producto
el precio del producto y la cantidad del mismo

finaliza con la creacion del producto dentro del diccionario de parametros
"""

def mostrar_inventario(inventario):
    print(inventario)
"""
me muestra los productos guardados en el inventario

recibe 1 parametro, el inventario de referencia

finaliza con la visualizacion del inventario en tiempo real
"""
def buscar_producto(inventario,nombre):
    for i in range(len(inventario)):
        busqueda = inventario[i]["nombre"]
        if busqueda == nombre:
            print(inventario[i])
        else:
            print("no se encontro el producto")
"""
busca un producto en nuestro diccionario de productos y lo trae completo

recibe 2 parametros, el diccionario de referencia y el  nombre del produco

finaliza con la visualizacion del producto que quieres consultar
"""
def actualizar_producto(inventario,nombre):
    for i in range(len(inventario)):
        busqueda = inventario[i]["nombre"]
        if busqueda == nombre:
            precio = float(input("ingrese el precio nuevo del producto: "))
            cantidad = int(input("ingrese la nueva cantidad del producto:  "))
            inventario[i]["precio"] = precio
            inventario[i]["cantidad"] = cantidad
        else:
            print("no encontramos")
"""
busca un producto y actualiza su nombre, precio o cantidad

recibe 2 parametros, el inventario de referencia y la nombre del producto
con el nombre del producto podemos acceder a su precio y cantidad

finaliza con la actualizacion del precio y del producto
"""

def elimnar_producto(inventario,nombre):
    for i in range(len(inventario)):
        if inventario[i]["nombre"] == nombre:
            del inventario[i]
            print("borradito")
            print(inventario)
        else:
            print("no hay match")
            continue
"""
busca un producto y lo elimina totalmente del diccionario

recibe 2 parametros, el inventario de referencia y el nombre del producto
con el nombre accedemos a todas las claves del producto

finaliza con la eliminacion del prodcuto en el diccionario
"""

def calcular_estadisticas(inventario):
    print(f"hay un total de: {len(inventario)} productos creados")
    precio_total = 0
    cantidad_productos = 0
    numero_mayor = 0
    cambio = 0

    for i in range(len(inventario)):
        precio_total = (inventario[i]["precio"] * inventario[i]["cantidad"]) + precio_total
        cantidad_productos = (inventario[i]["cantidad"]) + cantidad_productos
    if len(inventario)>1:
        x = inventario[0]["precio"]
        for i in range (len(inventario)):
            y = inventario[i]["precio"]
            if x>y:
                print("  ")
            else:
                x = inventario[i]["precio"]
        z = inventario[0]["cantidad"]
        for i in range (len(inventario)):
            w = inventario[i]["cantidad"]
            if z>w:
                print(" ")
            else:
                z = inventario[i]["cantidad"]


            
    else:
        print("hay 1 o menos productos guardados")
        print("ingrese mas productos para comprar precios")

    print(f"la cantidad mayor de productos es {z}")
    print(f"el precio mayor es de {x} de los productos")
    print(f"el precio total del inventario es: {precio_total}")
    print(f"la cantidad de productos es: {cantidad_productos}")
""" 
busca datos en general del diccionario, como cantidad de productos o valor total del mismo
entre otros

recibe 1 parametro y el inventario de referencia

finaliza con la visualizacion de varios datos sobre el inventario
"""

def guardar_csv(inventario, ruta, incluir_header = True):
    if not inventario:
        print("el inventario esta vacio")
    
    try:
        with open(ruta, mode='w', newline='', encoding='utf-8') as inventario_csv:
            writer = csv.DictWriter(inventario_csv, fieldnames=['nombre','precio','cantidad'])
            if incluir_header:
                writer.writeheader()
            writer.writerows(inventario)
        print(f"inventario guardado en: {ruta}")
    except PermissionError:
        print(f"Error de permisos al intentar escribir en: {ruta}")
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")
"""
guardamos el inventario en un archivo CSV con los campos
nombre,precio y cantidad

recibe un diccionario por parametro con el inventario
una ruta, que es la predeterminada o carpeta raiz
y agregamos el incluir_header para darle un encacezado a al archivo CSV
"""


def cargar_csv(ruta):
    productos_cargados = []
    filas_invalidas = 0

    if not os.path.exists(ruta):
        print(f"Error: el archivo no se encuentra en la ruta proporcionada: {ruta}")
        return [], filas_invalidas

    try:
        with open(ruta, mode='r', newline='', encoding='utf-8') as inventario_csv:
            reader = csv.DictReader(inventario_csv)

            if set(reader.fieldnames) != {'nombre', 'precio', 'cantidad'}:
                print("Error: el archivo no tiene el encabezado válido.")
                return [], filas_invalidas

            for fila in reader:
                try:
                    nombre = fila['nombre'].strip()
                    precio = float(fila['precio'])
                    cantidad = int(fila['cantidad'])

                    if precio < 0 or cantidad < 0:
                        raise ValueError()

                    productos_cargados.append({
                        'nombre': nombre,
                        'precio': precio,
                        'cantidad': cantidad
                    })

                except:
                    filas_invalidas += 1

        return productos_cargados, filas_invalidas

    except FileNotFoundError:
        print("Error: no se encuentra el archivo en la ruta indicada.")
    except UnicodeDecodeError:
        print("Error: codificación inválida.")
    except Exception as e:
        print(f"Error inesperado: {e}")

    return [], filas_invalidas