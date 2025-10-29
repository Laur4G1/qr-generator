class Employee:
    def __init__(self, employee_id: str, name: str, role: str, photo_url: str, status: str):
        self.employee_id = employee_id
        self.name = name
        self.role = role
        self.photo_url = photo_url
        self.status = status

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "role": self.role,
            "photo_url": self.photo_url,
            "status": self.status
        }