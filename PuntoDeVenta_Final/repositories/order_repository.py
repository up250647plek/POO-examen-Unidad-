from models.order import Order
from repositories.database import Database


class OrderRepository:
    @staticmethod
    def insert(order): 
        if order.id_order is not None:
            sql = "INSERT INTO ordenes (ordenID, fecha, employeeID) VALUES (%s, %s, %s)"
            Database.execute(sql, (order.id_order, order.fecha, order.employee_id))
            return order.id_order
        else:
            sql = "INSERT INTO ordenes (fecha, employeeID) VALUES (%s, %s)"
            Database.execute(sql, (order.fecha, order.employee_id))
            return Database.cursor.lastrowid

    @staticmethod
    def delete(ordenID):
        Database.execute("DELETE FROM detalleordenes WHERE ordenID = %s", (ordenID,))
        sql = "DELETE FROM ordenes WHERE ordenID = %s"
        return Database.execute(sql, (ordenID,)) > 0

    @staticmethod
    def update_fecha(ordenID, fecha):
        sql = "UPDATE ordenes SET fecha = %s WHERE ordenID = %s"
        return Database.execute(sql, (fecha, ordenID)) > 0

    @staticmethod
    def update_employee(ordenID, employee_id):
        sql = "UPDATE ordenes SET employeeID = %s WHERE ordenID = %s"
        return Database.execute(sql, (employee_id, ordenID)) > 0

    @staticmethod
    def get_by_id(ordenID):
        sql = '''
            SELECT o.ordenID, o.fecha, o.employeeID,
                CONCAT(e.FirstName, ' ', e.LastName) AS empleado_nombre,
                COALESCE(SUM(d.subtotal), 0) AS total_venta
            FROM ordenes o
            LEFT JOIN employees e ON o.employeeID = e.employeeID
            LEFT JOIN detalleordenes d ON o.ordenID = d.ordenID
            WHERE o.ordenID = %s
            GROUP BY o.ordenID, o.fecha, o.employeeID, e.FirstName, e.LastName
        '''
        rows = Database.query(sql, (ordenID,))
        if rows:
            r = rows[0]
            return Order(fecha=r[1], employee_id=r[2], empleado_nombre=r[3], id_order=r[0], total_venta=float(r[4]))
        return None

    @staticmethod
    def get_all():
        sql = '''
            SELECT o.ordenID, o.fecha, o.employeeID,
                CONCAT(e.FirstName, ' ', e.LastName) AS empleado_nombre
            FROM ordenes o
            LEFT JOIN employees e ON o.employeeID = e.employeeID
            ORDER BY o.ordenID
        '''
        rows = Database.query(sql)
        return [Order(fecha=r[1], employee_id=r[2], empleado_nombre=r[3], id_order=r[0]) for r in rows]

    @staticmethod
    def get_all_with_sales():
        sql = '''
            SELECT o.ordenID, o.fecha, o.employeeID,
                   CONCAT(e.FirstName, ' ', e.LastName) AS empleado_nombre,
                   COALESCE(SUM(d.subtotal), 0) AS total_venta
            FROM ordenes o
            LEFT JOIN employees e ON o.employeeID = e.employeeID
            LEFT JOIN detalleordenes d ON o.ordenID = d.ordenID
            GROUP BY o.ordenID, o.fecha, o.employeeID, e.FirstName, e.LastName
            ORDER BY o.ordenID
        '''
        rows = Database.query(sql)
        return [Order(fecha=r[1], employee_id=r[2], empleado_nombre=r[3], id_order=r[0], total_venta=float(r[4])) for r in rows]

    @staticmethod
    def get_orders_greater_than(min_venta):
        sql = '''
            SELECT o.ordenID, o.fecha, o.employeeID,
                   CONCAT(e.FirstName, ' ', e.LastName) AS empleado_nombre,
                   COALESCE(SUM(d.subtotal), 0) AS total_venta
            FROM ordenes o
            LEFT JOIN employees e ON o.employeeID = e.employeeID
            LEFT JOIN detalleordenes d ON o.ordenID = d.ordenID
            GROUP BY o.ordenID, o.fecha, o.employeeID, e.FirstName, e.LastName
            HAVING total_venta > %s
            ORDER BY total_venta DESC
        '''
        rows = Database.query(sql, (min_venta,))
        return [Order(fecha=r[1], employee_id=r[2], empleado_nombre=r[3], id_order=r[0], total_venta=float(r[4])) for r in rows]
