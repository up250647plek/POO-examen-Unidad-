from models.product import Product
from repositories.database import Database

'''
Ejecuta las operaciones SQL (altas, bajas, cambios, consultas y búsquedas) sobre la tabla de productos.
'''
class ProductRepository:
    @staticmethod
    def insert(product):
        sql = "INSERT INTO productos (descripcion, precio, stock) VALUES (%s, %s, %s)"
        Database.execute(sql, (product.name, product.price, product.stock))

    @staticmethod
    def delete(productoID):
        sql = "DELETE FROM productos WHERE productoID = %s"
        return Database.execute(sql, (productoID,)) > 0

    @staticmethod
    def update_name(productoID, descripcion):
        sql = "UPDATE productos SET descripcion = %s WHERE productoID = %s"
        return Database.execute(sql, (descripcion, productoID)) > 0

    @staticmethod
    def update_price(productoID, precio):
        sql = "UPDATE productos SET precio = %s WHERE productoID = %s"
        return Database.execute(sql, (precio, productoID)) > 0

    @staticmethod
    def update_stock(productoID, stock):
        sql = "UPDATE productos SET stock = %s WHERE productoID = %s"
        return Database.execute(sql, (stock, productoID)) > 0

    @staticmethod
    def get_by_id(productoID):
        sql = "SELECT productoID, descripcion, precio, stock FROM productos WHERE productoID = %s"
        rows = Database.query(sql, (productoID,))

        if rows:
            r = rows[0]
            return Product(r[1], r[2], r[3], r[0])
        return None

    @staticmethod
    def get_all():
        sql = "SELECT productoID, descripcion, precio, stock FROM productos"
        rows = Database.query(sql)

        return [Product(r[1], r[2], r[3], r[0]) for r in rows]

    @staticmethod
    def search_by_word(word):
        sql = "SELECT productoID, descripcion, precio, stock FROM productos WHERE descripcion LIKE %s"
        rows = Database.query(sql, (f"%{word}%",))

        return [Product(r[1], r[2], r[3], r[0]) for r in rows]
