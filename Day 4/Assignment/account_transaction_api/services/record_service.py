from fastapi import HTTPException
from pymysql.err import IntegrityError
from config.logger import logger

def insert_record(db, table, fields, data):
    values = [data.get(field) for field in fields]
    try:
        with db.cursor() as cursor:
            columns = ", ".join(fields)
            placeholders = ", ".join(["%s"] * len(fields))
            cursor.execute(
                f"INSERT INTO {table} ({columns}) VALUES ({placeholders})",
                values
            )
            new_id = cursor.lastrowid
            id_fields = {
                "doctors": "doctor_id", "appointments": "appointment_id",
                "accounts": "account_id", "transactions": "transaction_id",
                "categories": "category_id", "products": "product_id"
            }
            id_field = id_fields[table]
            cursor.execute(f"SELECT * FROM {table} WHERE {id_field}=%s", (new_id,))
            result = cursor.fetchone()
        db.commit()
        return result
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Duplicate record")
    except Exception:
        db.rollback()
        logger.exception("Insert failed")
        raise HTTPException(status_code=500, detail="Database error")

def list_records(db, table):
    with db.cursor() as c:
        c.execute("SELECT * FROM "+table+" ORDER BY 1")
        return c.fetchall()

def get_record(db, table, idfield, record_id):
    with db.cursor() as c:
        c.execute("SELECT * FROM "+table+" WHERE "+idfield+"=%s",(record_id,))
        row=c.fetchone()
    if not row: raise HTTPException(404,"Record not found")
    return row

def update_record(db, table, idfield, record_id, data):
    get_record(db,table,idfield,record_id)
    values={k:v for k,v in data.items() if v is not None}
    if table == "transactions" and "account_id" in values:
        parent_id = values["account_id"]
        with db.cursor() as cursor:
            cursor.execute("SELECT status FROM accounts WHERE account_id=%s", (parent_id,))
            parent = cursor.fetchone()
        if not parent or parent["status"] != "Active":
            raise HTTPException(status_code=400, detail="Parent does not exist or is inactive")
    if values:
        sql="UPDATE "+table+" SET "+", ".join(k+"=%s" for k in values)+" WHERE "+idfield+"=%s"
        try:
            with db.cursor() as c: c.execute(sql,list(values.values())+[record_id])
            db.commit()
        except IntegrityError:
            db.rollback(); raise HTTPException(409,"Duplicate record")
    return get_record(db,table,idfield,record_id)

def delete_record(db, table, idfield, record_id):
    get_record(db,table,idfield,record_id)
    with db.cursor() as c: c.execute("DELETE FROM "+table+" WHERE "+idfield+"=%s",(record_id,))
    db.commit()
    return {"message":"Record deleted successfully"}

def parent_detail(db, record_id):
    parent=get_record(db,"accounts","account_id",record_id)
    with db.cursor() as c:
        c.execute("SELECT * FROM transactions WHERE account_id=%s ORDER BY transaction_id",(record_id,))
        parent["transactions"]=c.fetchall()
    return parent

def child_detail(db, record_id):
    child=get_record(db,"transactions","transaction_id",record_id)
    child["account"]=get_record(db,"accounts","account_id",child["account_id"])
    return child

def create_child(db,data):
    parent=get_record(db,"accounts","account_id",data["account_id"])
    if parent["status"]!="Active": raise HTTPException(400,"Cannot assign to an inactive parent")
    return insert_record(db,"transactions",['transaction_reference', 'amount', 'transaction_type', 'account_id', 'status'],data)

def delete_parent(db,record_id):
    get_record(db,"accounts","account_id",record_id)
    with db.cursor() as c:
        c.execute("SELECT COUNT(*) AS total FROM transactions WHERE account_id=%s",(record_id,))
        if c.fetchone()["total"]: raise HTTPException(409,"Cannot delete parent with child records")
    return delete_record(db,"accounts","account_id",record_id)

def summary(db,record_id):
    get_record(db,"accounts","account_id",record_id)
    with db.cursor() as c:
        c.execute("SELECT COUNT(*) AS count, COALESCE(SUM(amount),0) AS total, AVG(amount) AS average, MIN(amount) AS minimum, MAX(amount) AS maximum FROM transactions WHERE account_id=%s",(record_id,))
        result=c.fetchone()
    return {"account_id":record_id,**result}

def search_amount(db, minimum, maximum):
    if minimum>maximum: raise HTTPException(400,"Minimum amount cannot exceed maximum amount")
    with db.cursor() as c:
        c.execute("SELECT * FROM transactions WHERE amount BETWEEN %s AND %s ORDER BY transaction_id",(minimum,maximum))
        return c.fetchall()

def filter_records(db,parent_id,status):
    if status not in ("Active","Inactive"): raise HTTPException(400,"Status must be Active or Inactive")
    with db.cursor() as c:
        c.execute("SELECT * FROM transactions WHERE account_id=%s AND status=%s ORDER BY transaction_id",(parent_id,status))
        return c.fetchall()

def top_records(db,limit):
    with db.cursor() as c:
        c.execute("SELECT * FROM transactions ORDER BY amount DESC,transaction_id ASC LIMIT %s",(limit,))
        return c.fetchall()
