from models.employee import Employee
from repositories.database import Database


class EmployeeRepository:
    @staticmethod
    def get_by_id(employeeID):
        sql = "SELECT employeeID, LastName, FirstName, BirthDate, HireDate FROM employees WHERE employeeID = %s"
        rows = Database.query(sql, (employeeID,))
        if rows:
            r = rows[0]
            return Employee(last_name=r[1], first_name=r[2], birth_date=r[3], hire_date=r[4], id_employee=r[0])
        return None

    @staticmethod
    def get_all():
        sql = "SELECT employeeID, LastName, FirstName, BirthDate, HireDate FROM employees ORDER BY employeeID"
        rows = Database.query(sql)
        return [
            Employee(last_name=r[1], first_name=r[2], birth_date=r[3], hire_date=r[4], id_employee=r[0])
            for r in rows
        ]
