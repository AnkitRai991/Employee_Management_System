
import psycopg2
from psycopg2 import IntegrityError


class Database:

    def __init__(self):

        self.connection = psycopg2.connect(
            host="localhost",
            database="employee_management",
            user="postgres",
            password="Ankit@123",
            port="5435"
        )

        self.cursor = self.connection.cursor()

    # CREATE
    def add_employee(self, employee):

        try:
            self.cursor.execute("""
                INSERT INTO employees
                (name, department, salary, employee_type)
                VALUES (%s, %s, %s, %s)
                RETURNING emp_id
            """, (
                employee.name,
                employee.department,
                employee.get_salary(),
                type(employee).__name__
            ))

            emp_id = self.cursor.fetchone()[0]
            self.connection.commit()

            return emp_id

        except IntegrityError:
            self.connection.rollback()
            raise ValueError("Database constraint violation")

    # READ
    def view_employees(self):

        self.cursor.execute("""
            SELECT * FROM employees
            ORDER BY emp_id
        """)

        return self.cursor.fetchall()

    # SEARCH
    def search_employee(self, emp_id):

        self.cursor.execute("""
            SELECT * FROM employees
            WHERE emp_id = %s
        """, (emp_id,))

        return self.cursor.fetchone()

    # UPDATE
    def update_employee(self, emp_id, name, department, salary):

        self.cursor.execute("""
            UPDATE employees
            SET name = %s,
                department = %s,
                salary = %s
            WHERE emp_id = %s
        """, (name, department, salary, emp_id))

        self.connection.commit()

        return self.cursor.rowcount > 0

    # DELETE
    def delete_employee(self, emp_id):

        self.cursor.execute("""
            DELETE FROM employees
            WHERE emp_id = %s
        """, (emp_id,))

        self.connection.commit()

        return self.cursor.rowcount > 0

    # AVERAGE SALARY
    def average_salary(self):

        self.cursor.execute("""
            SELECT AVG(salary) FROM employees
        """)

        return self.cursor.fetchone()[0]

    def close(self):

        self.cursor.close()
        self.connection.close()
