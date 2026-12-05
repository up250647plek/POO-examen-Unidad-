class Employee:
    def __init__(self, last_name, first_name, birth_date=None, hire_date=None, id_employee=None):
        self.id_employee = id_employee
        self.last_name = last_name
        self.first_name = first_name
        self.birth_date = birth_date
        self.hire_date = hire_date

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
