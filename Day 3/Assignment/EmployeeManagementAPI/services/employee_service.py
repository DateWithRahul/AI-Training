import pymysql
from config.database import get_db_connection
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate 

def get_all_employees():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name, email, department, salary FROM employees")
            return cursor.fetchall()
    finally:
        conn.close()

def get_employee_by_id(employee_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT id, name, email, department, salary FROM employees WHERE id = %s"
            cursor.execute(sql, (employee_id,))
            return cursor.fetchone()
    finally:
        conn.close()

def create_employee(data: EmployeeCreate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
                INSERT INTO employees (name, email, department, salary)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(sql, (data.name, data.email, data.department, data.salary))
            conn.commit()
            new_id = cursor.lastrowid
        return get_employee_by_id(new_id)
    except pymysql.err.IntegrityError as e:
        conn.rollback()
        print("MYSQL INTEGRITY ERROR:", e)
        return None
    finally:
        conn.close()

def update_employee(employee_id: int, data: EmployeeUpdate):
    existing = get_employee_by_id(employee_id)
    if not existing:
        return None

    updated_name = data.name if data.name is not None else existing["name"]
    updated_email = data.email if data.email is not None else existing["email"]
    updated_dept = data.department if data.department is not None else existing["department"]
    updated_salary = data.salary if data.salary is not None else existing["salary"]

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
                UPDATE employees
                SET name = %s, email = %s, department = %s, salary = %s
                WHERE id = %s
            """
            cursor.execute(sql, (updated_name, updated_email, updated_dept, updated_salary, employee_id))
            conn.commit()
        return get_employee_by_id(employee_id)
    except pymysql.err.IntegrityError:
        conn.rollback()
        return 'CONFLICT'
    finally:
        conn.close()

def delete_employee(employee_id: int) -> bool:
    existing = get_employee_by_id(employee_id)
    if not existing:
        return False

    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM employees WHERE id = %s", (employee_id,))
            conn.commit()
        return True
    finally:
        conn.close()
