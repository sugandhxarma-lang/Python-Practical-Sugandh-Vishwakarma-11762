# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<12} | "
            f"Role: {self.__class__.__name__:<16} | Net Pay: Rs. {self.calculate_salary():>10.2f}"
        )


class FullTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float, hra: float, da: float, bonus: float = 0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self) -> float:
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, hourly_rate: float, hours_worked: float):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id: str, name: str, department: str, stipend: float, attendance_factor: float):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = max(0.0, min(1.0, float(attendance_factor)))

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


def generate_payroll_report(employees: list):
    print("\n" + "=" * 90)
    print("UNIVERSITY MONTHLY PAYROLL REPORT")
    print("=" * 90)
    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()
    print("-" * 90)
    print(f"Total Employees: {len(employees)} | Total Monthly Expenditure: Rs. {total_expenditure:,.2f}")
    print("=" * 90)


def main():
    employees = [
        FullTimeEmployee("E101", "Aarav Sharma", "CSE", 60000, hra=12000, da=6000, bonus=5000),
        FullTimeEmployee("E102", "Priya Verma", "ECE", 55000, hra=11000, da=5500, bonus=3000),
        PartTimeEmployee("E201", "Rohan Gupta", "Physics", hourly_rate=800, hours_worked=45),
        PartTimeEmployee("E202", "Neha Patel", "Maths", hourly_rate=750, hours_worked=38),
        Intern("E301", "Kabir Joshi", "AI Lab", stipend=15000, attendance_factor=0.92),
        Intern("E302", "Ananya Singh", "Data Sci", stipend=14000, attendance_factor=1.0),
    ]
    generate_payroll_report(employees)


if __name__ == "__main__":
    main()
