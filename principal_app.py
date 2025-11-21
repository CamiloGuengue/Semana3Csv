from servicios import (agregar_producto,mostrar_inventario,buscar_producto,
                       actualizar_producto,elimnar_producto,calcular_estadisticas,guardar_csv,cargar_csv)
inventario = []

while True:
    print("MENU PRINCIPAL")
    print("1.Agregar un producto")
    print("2.Mostrar inventario")
    print("3.Buscar producto")
    print("4.Actualizar producto")
    print("5.eliminar producto")
    print("6.Ver estadisticas")
    print("7.Salir")
    print("8.Guardar csv")
    print("9.Cargar csv")
    opcion = int(input("INGRESE UNA OPCION:  "))
    match(opcion):
        case 1:
            nombre = input("ingrese nombre del producto:  ")
            precio = float(input(f"ingrese precio del producto {nombre}:  "))
            cantidad = int(input(f"ingrese la cantidad del producto{nombre}:  "))
            agregar_producto(inventario,nombre,precio,cantidad)
            print(inventario)
        case 2:
            mostrar_inventario(inventario)
            
        case 3:
            nombre = input("ingrese nombre del producto")
            buscar_producto(inventario,nombre)
        case 4:
            nombre = input("ingrese nombre del producto")
            actualizar_producto(inventario, nombre)
        case 5:
            nombre = input("ingrese el nombre del producto a borrar:  ")
            elimnar_producto(inventario,nombre)
        case 6:
            calcular_estadisticas(inventario)
        case 7:
            exit()
        case 8:
            guardar_csv(inventario, 'inventario.csv')
        case 9:
            cargados, invalidas = cargar_csv("inventario.csv")

            if not cargados:
                print("No se cargaron productos.")
            else:
                op = input("¿Sobrescribir inventario actual? (S/N): ").upper()

            if op == "S":
                inventario_actual = cargados
                accion = "Sobrescripción"

            else:
        # FUSIÓN
                for nuevo in cargados:
                    encontrado = False

                    for prod in inventario_actual:
                        if prod["nombre"] == nuevo["nombre"]:
                            prod["cantidad"] += nuevo["cantidad"]
                            if prod["precio"] != nuevo["precio"]:
                                prod["precio"] = nuevo["precio"]
                            encontrado = True
                            break

                    if not encontrado:
                        inventario_actual.append(nuevo)

                accion = "Fusión"

            print(f"\nInventario actualizado:")
            mostrar_inventario(inventario_actual)

        case _:
            print("ingrese un valor valido (1 al 7)")

