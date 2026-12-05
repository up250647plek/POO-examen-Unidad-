from repositories.database import Database
from views.product_view import ProductView
from views.order_view import OrderView


def menu_productos():
    while True:
        print("\n--- GESTIÓN DE PRODUCTOS ---")
        print("1. Alta de producto")
        print("2. Baja de producto")
        print("3. Modificar producto")
        print("4. Mostrar lista de productos")
        print("5. Buscar producto por palabra")
        print("6. Consultar producto por ID")
        print("0. Volver al menú principal")

        op = input("Elige una opción: ").strip()
        if op == "1":
            ProductView.alta_view()
        elif op == "2":
            ProductView.baja_view()
        elif op == "3":
            ProductView.cambio_view()
        elif op == "4":
            ProductView.lista_view()
        elif op == "5":
            ProductView.buscar_view()
        elif op == "6":
            ProductView.consulta_view()
        elif op == "0":
            break
        else:
            print("Opción no válida.")


def submenu_abc_ordenes():
    while True:
        print("\n--- ABC DE ÓRDENES ---")
        print("1. Alta de orden")
        print("2. Baja de orden")
        print("3. Modificar orden (empleado / fecha)")
        print("4. Consultar orden por ID")
        print("0. Regresar")

        op = input("Elige una opción: ").strip()
        if op == "1":
            OrderView.alta_orden_view()
        elif op == "2":
            OrderView.baja_orden_view()
        elif op == "3":
            OrderView.cambio_orden_view()
        elif op == "4":
            OrderView.consulta_orden_view()
        elif op == "0":
            break
        else:
            print("Opción no válida.")


def submenu_productos_orden():
    while True:
        print("\n--- PRODUCTOS DE UNA ORDEN (DETALLE) ---")
        print("1. Agregar producto a una orden")
        print("2. Eliminar producto de una orden")
        print("3. Modificar cantidad de un producto")
        print("4. Consultar detalle por ID")
        print("0. Regresar")

        op = input("Elige una opción: ").strip()
        if op == "1":
            OrderView.alta_detalle_view()
        elif op == "2":
            OrderView.baja_detalle_view()
        elif op == "3":
            OrderView.cambio_detalle_view()
        elif op == "4":
            OrderView.consulta_detalle_id_view()
        elif op == "0":
            break
        else:
            print("Opción no válida.")


def submenu_reportes_ordenes():
    while True:
        print("\n--- CONSULTAS Y REPORTES DE VENTAS ---")
        print("1. Mostrar lista de órdenes")
        print("2. Mostrar lista de órdenes con su venta $")
        print("3. Mostrar detalle completo de una orden con su venta total")
        print("4. Buscar órdenes mayores a cierta venta $")
        print("0. Regresar")

        op = input("Elige una opción: ").strip()
        if op == "1":
            OrderView.lista_ordenes_view()
        elif op == "2":
            OrderView.lista_ordenes_con_venta_view()
        elif op == "3":
            OrderView.detalle_orden_con_total_view()
        elif op == "4":
            OrderView.ordenes_mayores_a_view()
        elif op == "0":
            break
        else:
            print("Opción no válida.")


def menu_ordenes():
    while True:
        print("\n--- GESTIÓN DE ÓRDENES ---")
        print("1. Administrar órdenes (Alta, Baja, Cambio, Consulta)")
        print("2. Productos de una orden / Detalles (Agregar, Quitar, Modificar)")
        print("3. Listados y reportes de venta ($)")
        print("0. Volver al menú principal")

        op = input("Elige una opción: ").strip()
        if op == "1":
            submenu_abc_ordenes()
        elif op == "2":
            submenu_productos_orden()
        elif op == "3":
            submenu_reportes_ordenes()
        elif op == "0":
            break
        else:
            print("Opción no válida.")


def main():
    Database.open()
    try:
        while True:
            print("\n========================================")
            print("       SISTEMA PUNTO DE VENTA (POS)     ")
            print("========================================")
            print("1. Productos")
            print("2. Órdenes / Tickets")
            print("0. Salir")

            op = input("Elige una opción: ").strip()

            if op == "1":
                menu_productos()
            elif op == "2":
                menu_ordenes()
            elif op == "0":
                print("\nSaliendo del Sistema Punto de Venta...")
                break
            else:
                print("\nOpción no válida.")

    finally:
        Database.close()


if __name__ == "__main__":
    main()