class OrderDetail:
    def __init__(self, id_order, id_product, cantidad, precio_unitario, subtotal=None, id_detail=None, producto_nombre=None):
        self.id_detail = id_detail
        self.id_order = id_order
        self.id_product = id_product
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.subtotal = subtotal if subtotal is not None else float(cantidad) * float(precio_unitario)
        self.producto_nombre = producto_nombre
