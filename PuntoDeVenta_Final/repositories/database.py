import mysql.connector

class Database:
    conexion = None
    cursor = None

    @staticmethod
    def open():
        Database.conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="karim0601",
            database="ordenes_db"
        )
        Database.cursor = Database.conexion.cursor()

    @staticmethod
    def execute(consulta, datos=None): # INSERT/ UPDATE/ DELETE
        if datos is None:
            Database.cursor.execute(consulta)
        else:
            Database.cursor.execute(consulta, datos)
        Database.conexion.commit()
        return Database.cursor.rowcount

    @staticmethod
    def query(consulta, datos=None): # SELECT
        if datos is None:
            Database.cursor.execute(consulta)
        else:
            Database.cursor.execute(consulta, datos)
        return Database.cursor.fetchall()

    @staticmethod
    def close():
        Database.cursor.close()
        Database.conexion.close()
