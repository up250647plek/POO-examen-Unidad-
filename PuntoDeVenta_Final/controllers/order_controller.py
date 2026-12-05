from datetime import datetime
from models.order import Order
from models.order_detail import OrderDetail
from repositories.order_repository import OrderRepository
from repositories.order_detail_repository import OrderDetailRepository
from repositories.product_repository import ProductRepository
from repositories.employee_repository import EmployeeRepository


class OrderController:
    # Convierte "DD/MM/YYYY" (como lo escribe el usuario) a "YYYY-MM-DD" (como lo pide MySQL)
    @staticmethod
    def convertir_fecha(fecha):
        try:
            return datetime.strptime(fecha, "%d/%m/%Y").strftime("%Y-%m-%d")
        except ValueError:
            return None

    # --- EMPLEADOS (Punto 11) ---
    @staticmethod
    def lista_empleados():
        return EmployeeRepository.get_all()

    @staticmethod
    def buscar_empleado(employee_id):
        return EmployeeRepository.get_by_id(employee_id)

    #ÓRDENES (Punto 5, 7, 8, 9, 10, 11)
    @staticmethod
    def alta_orden(employee_id, fecha=None, id_order=None):
        emp = EmployeeRepository.get_by_id(employee_id)
        if not emp:
            return None, f"No existe un empleado con ID {employee_id}."

        if not fecha:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            fecha = OrderController.convertir_fecha(fecha)
            if not fecha:
                return None, "Fecha inválida. Usa el formato DD/MM/YYYY, por ejemplo 06/01/2007."

        order = Order(fecha=fecha, employee_id=employee_id, id_order=id_order)
        nuevo_id = OrderRepository.insert(order)
        return nuevo_id, f"Orden #{nuevo_id} creada (Atendió: {emp.full_name})."

    @staticmethod
    def baja_orden(id_order):
        detalles = OrderDetailRepository.get_by_order(id_order)
        for d in detalles:
            prod = ProductRepository.get_by_id(d.id_product)
            if prod:
                ProductRepository.update_stock(prod.id_product, prod.stock + d.cantidad)
        return OrderRepository.delete(id_order)

    @staticmethod
    def cambio_empleado(id_order, employee_id):
        emp = EmployeeRepository.get_by_id(employee_id)
        if not emp:
            return False, f"No existe un empleado con ID {employee_id}."
        ok = OrderRepository.update_employee(id_order, employee_id)
        return ok, f"Empleado actualizado a {emp.full_name}." if ok else "No se pudo actualizar."

    @staticmethod
    def cambio_fecha(id_order, fecha):
        fecha = OrderController.convertir_fecha(fecha)
        if not fecha:
            return False
        return OrderRepository.update_fecha(id_order, fecha)

    @staticmethod
    def consulta_orden(id_order):
        return OrderRepository.get_by_id(id_order)

    @staticmethod
    def lista_ordenes():
        return OrderRepository.get_all()

    @staticmethod
    def lista_ordenes_con_venta():
        return OrderRepository.get_all_with_sales()

    @staticmethod
    def ordenes_mayores_a(min_venta):
        return OrderRepository.get_orders_greater_than(min_venta)

    # --- DETALLE DE ÓRDENES (Punto 6 y 9) ---
    @staticmethod
    def alta_detalle(id_order, id_product, cantidad):
        orden = OrderRepository.get_by_id(id_order)
        if not orden:
            return False, "La orden no existe."

        producto = ProductRepository.get_by_id(id_product)
        if not producto:
            return False, "El producto no existe."

        if cantidad <= 0:
            return False, "La cantidad debe ser mayor a 0."

        if producto.stock < cantidad:
            return False, f"Stock insuficiente (disponible: {producto.stock})."

        precio_unit = float(producto.price)
        subtotal = cantidad * precio_unit

        detail = OrderDetail(
            id_order=id_order,
            id_product=id_product,
            cantidad=cantidad,
            precio_unitario=precio_unit,
            subtotal=subtotal
        )
        OrderDetailRepository.insert(detail)
        ProductRepository.update_stock(id_product, producto.stock - cantidad)
        return True, "Producto agregado al detalle de la orden."

    @staticmethod
    def baja_detalle(id_detail):
        detalle = OrderDetailRepository.get_by_id(id_detail)
        if not detalle:
            return False, "No se encontró ese detalle."

        producto = ProductRepository.get_by_id(detalle.id_product)
        if producto:
            ProductRepository.update_stock(producto.id_product, producto.stock + detalle.cantidad)

        OrderDetailRepository.delete(id_detail)
        return True, "Detalle eliminado y stock restaurado."

    @staticmethod
    def cambio_cantidad_detalle(id_detail, nueva_cantidad):
        #el chequeador
        if nueva_cantidad <= 0:
            return False, "La cantidad debe ser mayor a 0."

        detalle = OrderDetailRepository.get_by_id(id_detail)
        if not detalle:
            return False, "No se encontró ese detalle."

        producto = ProductRepository.get_by_id(detalle.id_product)
        if not producto:
            return False, "El producto asociado no existe."

        diferencia = nueva_cantidad - detalle.cantidad
        if diferencia > 0 and producto.stock < diferencia:
            return False, f"Stock insuficiente para aumentar (disponible: {producto.stock})."
        #hasta aqui se ejecuta si todo bien
        nuevo_subtotal = nueva_cantidad * float(detalle.precio_unitario)
        OrderDetailRepository.update_cantidad(id_detail, nueva_cantidad, nuevo_subtotal)
        ProductRepository.update_stock(producto.id_product, producto.stock - diferencia)
        return True, "Cantidad y subtotal actualizados correctamente."

    @staticmethod
    def consulta_detalle_por_id(id_detail):
        return OrderDetailRepository.get_by_id(id_detail)

    @staticmethod
    def detalles_de_orden(id_order):
        return OrderDetailRepository.get_by_order(id_order)
