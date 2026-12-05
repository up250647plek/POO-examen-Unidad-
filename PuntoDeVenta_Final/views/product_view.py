from tabulate import tabulate
from controllers.product_controller import ProductController

class ProductView:
    @staticmethod
    def show_products(products):
        if not products:
            print("No hay productos para mostrar.")
            return
        tabla = [[p.id_product, p.name, f"${p.price:.2f}", p.stock] for p in products]
        print(tabulate(tabla, headers=["ID", "Nombre", "Precio", "Stock"], tablefmt="grid"))

    @staticmethod
    def alta_view():
        print("\n=== ALTA DE PRODUCTO ===")
        while True:
            name = input("Nombre: ")
            price = float(input("Precio: "))
            stock = int(input("Stock: "))
            ProductController.alta(name, price, stock)
            print("Producto agregado.")

            seguir = input("¿Agregar otro producto? (s/n): ").lower()
            if seguir != "s":
                break

    @staticmethod
    def baja_view():
        print("\n=== BAJA DE PRODUCTO ===")
        id_product = int(input("ID del producto a eliminar: "))
        if ProductController.baja(id_product):
            print("Producto eliminado.")
        else:
            print("No se encontró ese producto.")

    @staticmethod
    def cambio_view():
        print("\n=== CAMBIO DE PRODUCTO ===")
        id_product = int(input("ID del producto a modificar: "))
        actual = ProductController.consulta(id_product)

        if not actual:
            print("No se encontró ese producto.")
            return

        while True:
            print(f"\nProducto actual -> ID: {actual.id_product} | Nombre: {actual.name} | Precio: ${actual.price:.2f} | Stock: {actual.stock}")
            print("\n¿Qué atributo deseas modificar?")
            print("1. Nombre (name)")
            print("2. Precio (price)")
            print("3. Stock (stock)")
            print("0. Regresar")

            sub_op = input("Elige una opción: ").strip()

            if sub_op == "1":
                nuevo_nombre = input("\nNuevo nombre: ")
                if ProductController.cambio_nombre(id_product, nuevo_nombre):
                    actual = ProductController.consulta(id_product)
                    print("Nombre actualizado.")

            elif sub_op == "2":
                nuevo_precio = float(input("\nNuevo precio: "))
                if ProductController.cambio_precio(id_product, nuevo_precio):
                    actual = ProductController.consulta(id_product)
                    print("Precio actualizado.")

            elif sub_op == "3":
                nuevo_stock = int(input("\nNuevo stock: "))
                if ProductController.cambio_stock(id_product, nuevo_stock):
                    actual = ProductController.consulta(id_product)
                    print("Stock actualizado.")

            elif sub_op == "0":
                print("\nRegresando...")
                break

            else:
                print("\nOpción no válida.")

    @staticmethod
    def consulta_view():
        print("\n=== CONSULTA DE PRODUCTO ===")
        id_product = int(input("ID del producto: "))
        p = ProductController.consulta(id_product)

        if p:
            ProductView.show_products([p])
        else:
            print("No se encontró ese producto.")

    @staticmethod
    def lista_view():
        print("\n=== LISTA DE PRODUCTOS ===")
        products = ProductController.lista()
        ProductView.show_products(products)

    @staticmethod
    def buscar_view():
        print("\n=== BUSCAR PRODUCTO POR PALABRA ===")
        palabra = input("Palabra a buscar: ").strip()
        products = ProductController.buscar_palabra(palabra)
        ProductView.show_products(products)