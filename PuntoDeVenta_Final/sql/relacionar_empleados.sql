USE ordenes;

-- Agrega la llave foránea employeeID en ordenes apuntando a employees(employeeID)
-- Si ya existe la columna employeeID en ordenes, omite la primera línea.
ALTER TABLE ordenes ADD COLUMN employeeID INT;
ALTER TABLE ordenes ADD CONSTRAINT fk_ordenes_employees
    FOREIGN KEY (employeeID) REFERENCES employees(employeeID);
