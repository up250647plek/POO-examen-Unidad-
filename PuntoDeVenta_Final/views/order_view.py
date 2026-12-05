from tabulate import tabulate
from controllers.order_controller import OrderController
from controllers.product_controller import ProductController
from views.product_view import ProductView
from models.order_detail import OrderDetail


class OrderView:
    @staticmethod
    def _format_empleado(order): # formatea la información del empleado que atendió la orden (mostrar el nombre completo si está disponible, o solo el ID si no lo está)
        if order.empleado_nombre:
            return f"{order.empleado_nombre} (ID: {order.employee_id})"
        elif order.employee_id:
            return f"ID: {order.employee_id}"
        return "Sin asignar"

    @staticmethod
    def _mostrar_empleados():
        empleados = OrderController.lista_empleados()
        print("\n--- Empleados disponibles ---")
        tabla = [[e.id_employee, e.full_name] for e in empleados]
        print(tabulate(tabla, headers=["ID", "Nombre"], tablefmt="grid"))

    @staticmethod
    def alta_orden_view(): # arma el ticket en memoria y solo lo guarda en la BD si se confirma
        print("\n=== ALTA DE ORDEN (TICKET) ===")
        OrderView._mostrar_empleados()
        employee_id = int(input("ID del empleado que atiende: "))

        emp = OrderController.buscar_empleado(employee_id)
        if not emp:
            print(f"No existe un empleado con ID {employee_id}.")
            return

        carrito = []  # aquí se juntan los productos, todavía NO van a la base de datos

        while True:
            print("\n--- Productos disponibles ---")
            ProductView.show_products(ProductController.lista())
            id_product = int(input("ID del producto a agregar: "))
            cantidad = int(input("Cantidad: "))

            producto = ProductController.consulta(id_product)
            if not producto:
                print("El producto no existe.")
            elif cantidad <= 0:
                print("La cantidad debe ser mayor a 0.")
            else:
                # cuánto de este producto ya está en el carrito
                ya_en_carrito = 0
                for d in carrito:
                    if d.id_product == id_product:
                        ya_en_carrito += d.cantidad

                if producto.stock < ya_en_carrito + cantidad:
                    print(f"Stock insuficiente (disponible: {producto.stock - ya_en_carrito}).")
                else:
                    detalle = OrderDetail(
                        id_order=None,  # todavía no existe la orden
                        id_product=id_product,
                        cantidad=cantidad,
                        precio_unitario=float(producto.price),
                        producto_nombre=producto.name
                    )
                    carrito.append(detalle)
                    print("Producto agregado al ticket (todavía no se guarda).")

            seguir = input("¿Agregar otro producto? (s/n): ").strip().lower()
            if seguir != "s":
                break

        if not carrito:
            print("El ticket quedó vacío, no se guardó nada.")
            return

        # mostrar el ticket antes de confirmar
        total = 0
        tabla = []
        for d in carrito:
            tabla.append([d.producto_nombre, d.cantidad, f"${d.precio_unitario:.2f}", f"${d.subtotal:.2f}"])
            total += d.subtotal
        print(f"\n--- TICKET (Atiende: {emp.full_name}) ---")
        print(tabulate(tabla, headers=["Producto", "Cant", "P.U.", "Subtotal"], tablefmt="grid"))
        print(f"TOTAL: ${total:.2f}")

        confirmar = input("¿Confirmar y guardar la venta? (s/n): ").strip().lower()
        if confirmar != "s":
            print("Venta cancelada. No se guardó nada y el stock sigue igual.")
            return

        # ahora sí, todo se manda a la base de datos
        orden_id, msg = OrderController.alta_orden(employee_id=employee_id)
        print(msg)
        for d in carrito:
            ok, msg = OrderController.alta_detalle(orden_id, d.id_product, d.cantidad)
            print(msg)

    @staticmethod
    def baja_orden_view():
        print("\n=== BAJA DE ORDEN ===")
        id_order = int(input("ID de la orden a eliminar: "))
        if OrderController.baja_orden(id_order):
            print("Orden eliminada (y stock restaurado).")
        else:
            print("No se encontró esa orden.")

    @staticmethod
    def cambio_orden_view(): # permite cambiar el empleado que atendió la orden o la fecha de la orden
        print("\n=== CAMBIO DE ORDEN ===")
        id_order = int(input("ID de la orden a modificar: "))
        actual = OrderController.consulta_orden(id_order)

        if not actual:
            print("No se encontró esa orden.")
            return

        while True:
            emp_str = OrderView._format_empleado(actual)
            print(f"\nOrden actual -> ID: {actual.id_order} | Fecha: {actual.fecha} | Empleado: {emp_str} | Venta: ${actual.total_venta:.2f}")
            print("1. Cambiar empleado que atendió (employeeID)")
            print("2. Cambiar fecha")
            print("0. Regresar")

            sub_op = input("Elige una opción: ").strip()
            if sub_op == "1":
                OrderView._mostrar_empleados()
                nuevo_emp_id = int(input("Nuevo ID de empleado: "))
                ok, msg = OrderController.cambio_empleado(id_order, nuevo_emp_id)
                print(msg)
                if ok:
                    actual = OrderController.consulta_orden(id_order)
            elif sub_op == "2":
                nueva_fecha = input("Nueva fecha (DD/MM/YYYY): ").strip()
                if OrderController.cambio_fecha(id_order, nueva_fecha):
                    actual = OrderController.consulta_orden(id_order)
                    print("Fecha actualizada.")
            elif sub_op == "0":
                break
            else:
                print("Opción no válida.")

    @staticmethod
    def consulta_orden_view():
        print("\n=== CONSULTA DE ORDEN ===")
        id_order = int(input("ID de la orden: "))
        o = OrderController.consulta_orden(id_order)
        if o:
            tabla = [[o.id_order, o.fecha, OrderView._format_empleado(o), f"${o.total_venta:.2f}"]]
            print(tabulate(tabla, headers=["ID Orden", "Fecha", "Empleado", "Venta Total"], tablefmt="grid"))
        else:
            print("No se encontró esa orden.")

    @staticmethod
    def _agregar_productos_a_orden(id_order):
        while True:
            print("\n--- Productos disponibles ---")
            ProductView.show_products(ProductController.lista())
            id_product = int(input("ID del producto a agregar: "))
            cantidad = int(input("Cantidad: "))

            ok, msg = OrderController.alta_detalle(id_order, id_product, cantidad)
            print(msg)

            seguir = input("¿Agregar otro producto a esta orden? (s/n): ").strip().lower()
            if seguir != "s":
                break

    @staticmethod
    def alta_detalle_view():
        print("\n=== ALTA DE DETALLE DE ORDEN ===")
        id_order = int(input("ID de la orden: "))
        orden = OrderController.consulta_orden(id_order)
        if not orden:
            print("No se encontró esa orden.")
            return
        OrderView._agregar_productos_a_orden(id_order)

    @staticmethod
    def baja_detalle_view():
        print("\n=== BAJA DE DETALLE DE ORDEN ===")
        id_order = int(input("ID de la orden: "))
        detalles = OrderController.detalles_de_orden(id_order)
        if not detalles:
            print("Esta orden no tiene detalles registrados.")
            return

        tabla = [[d.id_detail, d.producto_nombre, d.cantidad, f"${d.precio_unitario:.2f}", f"${d.subtotal:.2f}"] for d in detalles]
        print(tabulate(tabla, headers=["Detalle ID", "Producto", "Cant", "P.U.", "Subtotal"], tablefmt="grid"))

        id_detail = int(input("ID del detalle a eliminar: "))
        ok, msg = OrderController.baja_detalle(id_detail)
        print(msg)

    @staticmethod
    def cambio_detalle_view():
        print("\n=== CAMBIO DE DETALLE DE ORDEN ===")
        id_order = int(input("ID de la orden: "))
        detalles = OrderController.detalles_de_orden(id_order)
        if not detalles:
            print("Esta orden no tiene detalles registrados.")
            return

        tabla = [[d.id_detail, d.producto_nombre, d.cantidad, f"${d.precio_unitario:.2f}", f"${d.subtotal:.2f}"] for d in detalles]
        print(tabulate(tabla, headers=["Detalle ID", "Producto", "Cant", "P.U.", "Subtotal"], tablefmt="grid"))

        id_detail = int(input("ID del detalle a modificar: "))
        nueva_cant = int(input("Nueva cantidad: "))
        ok, msg = OrderController.cambio_cantidad_detalle(id_detail, nueva_cant)
        print(msg)

    @staticmethod
    def consulta_detalle_id_view():
        print("\n=== CONSULTA DE DETALLE POR ID ===")
        id_detail = int(input("ID del detalle: "))
        d = OrderController.consulta_detalle_por_id(id_detail)
        if d:
            tabla = [[d.id_detail, d.id_order, f"{d.producto_nombre} (ID {d.id_product})", d.cantidad, f"${d.precio_unitario:.2f}", f"${d.subtotal:.2f}"]]
            #tabulate crea la tabla  aqui es la cabeza                                                              aqui es el diseño del cuerpo
            print(tabulate(tabla, headers=["Detalle ID", "Orden ID", "Producto", "Cantidad", "P.U.", "Subtotal"], tablefmt="grid"))
        else:
            print("No se encontró ese detalle.")

    @staticmethod
    def lista_ordenes_view():
        print("\n=== LISTA DE ÓRDENES ===")
        ordenes = OrderController.lista_ordenes()
        if not ordenes:
            print("No hay órdenes registradas.")
            return
        tabla = [[o.id_order, o.fecha, OrderView._format_empleado(o)] for o in ordenes]
        print(tabulate(tabla, headers=["Orden ID", "Fecha", "Empleado"], tablefmt="grid"))

    @staticmethod
    def lista_ordenes_con_venta_view():
        print("\n=== LISTA DE ÓRDENES CON SU VENTA ($) ===")
        ordenes = OrderController.lista_ordenes_con_venta()
        if not ordenes:
            print("No hay órdenes registradas.")
            return
        tabla = [[o.id_order, o.fecha, OrderView._format_empleado(o), f"${o.total_venta:.2f}"] for o in ordenes]
        print(tabulate(tabla, headers=["Orden ID", "Fecha", "Empleado", "Venta"], tablefmt="grid"))

    @staticmethod
    def detalle_orden_con_total_view():
        print("\n=== DETALLE DE ORDEN (TICKET) ===")
        id_order = int(input("ID de la orden: "))
        orden = OrderController.consulta_orden(id_order)
        if not orden:
            print("No se encontró esa orden.")
            return

        emp_str = OrderView._format_empleado(orden)
        detalles = OrderController.detalles_de_orden(id_order)
        print("-" * 68)
        print(f"Orden #{orden.id_order} | Fecha: {orden.fecha} | Atendió: {emp_str}")
        print("-" * 68)
        if not detalles:
            print("  (Sin productos en esta orden)")
        else:
            tabla = [
                [d.id_detail, f"{d.producto_nombre} (ID {d.id_product})", d.cantidad, f"${d.precio_unitario:.2f}", f"${d.subtotal:.2f}"]
                for d in detalles
            ]
            print(tabulate(tabla, headers=["Det #", "Producto", "Cant", "P.U.", "Subtotal"], tablefmt="grid"))
        print("-" * 68)
        print(f"VENTA TOTAL: ${orden.total_venta:.2f}")
        print("-" * 68)

    @staticmethod
    def ordenes_mayores_a_view():
        print("\n=== ÓRDENES MAYORES A CIERTA VENTA ($) ===")
        min_venta = float(input("Mostrar órdenes con venta mayor a $: "))
        ordenes = OrderController.ordenes_mayores_a(min_venta)
        if not ordenes:
            print(f"No hay órdenes con venta mayor a ${min_venta:.2f}.")
            return
        tabla = [[o.id_order, o.fecha, OrderView._format_empleado(o), f"${o.total_venta:.2f}"] for o in ordenes]
        print(tabulate(tabla, headers=["Orden ID", "Fecha", "Empleado", "Venta"], tablefmt="grid"))