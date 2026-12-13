from fastapi import FastAPI, Depends, Query
from config.database import get_connection
from config.logger import logger
from schemas.categorie_schema import ParentCreate, ParentUpdate
from schemas.product_schema import ChildCreate, ChildUpdate
from services.record_service import *

app=FastAPI(title="Product Management Api")

def database():
    db=get_connection()
    try: yield db
    finally: db.close()

@app.get("/")
def home(): return {"message":"API is running"}

@app.post("/categories",status_code=201)
def create_parent(data:ParentCreate,db=Depends(database)):
    return insert_record(db,"categories",['category_name', 'description', 'status'],data.model_dump())

@app.get("/categories")
def get_parents(db=Depends(database)): return list_records(db,"categories")

@app.get("/categories/{record_id}")
def get_parent(record_id:int,db=Depends(database)): return parent_detail(db,record_id)

@app.put("/categories/{record_id}")
def put_parent(record_id:int,data:ParentUpdate,db=Depends(database)):
    return update_record(db,"categories","category_id",record_id,data.model_dump(exclude_unset=True))

@app.delete("/categories/{record_id}")
def remove_parent(record_id:int,db=Depends(database)): return delete_parent(db,record_id)

@app.post("/products",status_code=201)
def create_child_route(data:ChildCreate,db=Depends(database)): return create_child(db,data.model_dump())


@app.get("/products")
def get_children(db=Depends(database)): return list_records(db,"products")

@app.get("/products/{record_id}")
def get_child_route(record_id:int,db=Depends(database)): return child_detail(db,record_id)

@app.put("/products/{record_id}")
def put_child(record_id:int,data:ChildUpdate,db=Depends(database)):
    return update_record(db,"products","product_id",record_id,data.model_dump(exclude_unset=True))

@app.delete("/products/{record_id}")
def remove_child(record_id:int,db=Depends(database)):
    return delete_record(db,"products","product_id",record_id)
