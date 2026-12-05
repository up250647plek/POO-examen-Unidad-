from models.product import Product
from repositories.product_repository import ProductRepository


class ProductController:
    @staticmethod
    def alta(name, price, stock):
        product = Product(name, price, stock)
        ProductRepository.insert(product)

    @staticmethod
    def baja(id_product):
        return ProductRepository.delete(id_product)

    @staticmethod
    def cambio_nombre(id_product, name):
        return ProductRepository.update_name(id_product, name)

    @staticmethod
    def cambio_precio(id_product, price):
        return ProductRepository.update_price(id_product, price)

    @staticmethod
    def cambio_stock(id_product, stock):
        return ProductRepository.update_stock(id_product, stock)

    @staticmethod
    def consulta(id_product):
        return ProductRepository.get_by_id(id_product)
    
    @staticmethod
    def lista():
        return ProductRepository.get_all()

    @staticmethod
    def buscar_palabra(word):
        return ProductRepository.search_by_word(word)
