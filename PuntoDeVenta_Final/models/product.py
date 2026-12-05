class Product: # definir estructura para guardar y validar información (RAM)
    def __init__(self, name, price, stock, id_product=None):
        self.id_product = id_product
        self.name = name
        self.price = price
        self.stock = stock
