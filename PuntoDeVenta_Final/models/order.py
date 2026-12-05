class Order:
    def __init__(self, fecha, employee_id=None, empleado_nombre=None, id_order=None, total_venta=0.0):
        self.id_order = id_order
        self.fecha = fecha
        self.employee_id = employee_id
        self.empleado_nombre = empleado_nombre
        self.total_venta = total_venta
