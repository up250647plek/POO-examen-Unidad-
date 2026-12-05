from models.order_detail import OrderDetail
from repositories.database import Database


class OrderDetailRepository:
    @staticmethod
    def insert(detail):
        sql = '''
            INSERT INTO detalleordenes (cantidad, precioUnitario, ordenID, productoID, subtotal)
            VALUES (%s, %s, %s, %s, %s)
        '''
        Database.execute(
            sql,
            (detail.cantidad, detail.precio_unitario, detail.id_order, detail.id_product, detail.subtotal)
        )
        return Database.cursor.lastrowid

    @staticmethod
    def delete(detalleID):
        sql = "DELETE FROM detalleordenes WHERE detalleID = %s"
        return Database.execute(sql, (detalleID,)) > 0

    @staticmethod
    def update_cantidad(detalleID, cantidad, subtotal):
        sql = "UPDATE detalleordenes SET cantidad = %s, subtotal = %s WHERE detalleID = %s"
        return Database.execute(sql, (cantidad, subtotal, detalleID)) > 0

    @staticmethod
    def get_by_id(detalleID):
        sql = '''
            SELECT d.detalleID, d.ordenID, d.productoID, d.cantidad, d.precioUnitario, d.subtotal, p.descripcion
            FROM detalleordenes d
            LEFT JOIN productos p ON d.productoID = p.productoID
            WHERE d.detalleID = %s
        '''
        rows = Database.query(sql, (detalleID,))
        if rows:
            r = rows[0]
            nombre = r[6] if r[6] else f"Producto #{r[2]}"
            return OrderDetail(
                id_order=r[1],
                id_product=r[2],
                cantidad=r[3],
                precio_unitario=float(r[4]),
                subtotal=float(r[5]),
                id_detail=r[0],
                producto_nombre=nombre
            )
        return None

    @staticmethod
    def get_by_order(ordenID):
        sql = '''
            SELECT d.detalleID, d.ordenID, d.productoID, d.cantidad, d.precioUnitario, d.subtotal, p.descripcion
            FROM detalleordenes d
            LEFT JOIN productos p ON d.productoID = p.productoID
            WHERE d.ordenID = %s
            ORDER BY d.detalleID
        '''
        rows = Database.query(sql, (ordenID,))
        result = []
        for r in rows:
            nombre = r[6] if r[6] else f"Producto #{r[2]}"
            result.append(
                OrderDetail(
                    id_order=r[1],
                    id_product=r[2],
                    cantidad=r[3],
                    precio_unitario=float(r[4]),
                    subtotal=float(r[5]),
                    id_detail=r[0],
                    producto_nombre=nombre
                )
            )
        return result
