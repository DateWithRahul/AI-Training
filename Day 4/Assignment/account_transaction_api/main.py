from fastapi import FastAPI, Depends, Query
from config.database import get_connection
from config.logger import logger
from schemas.account_schema import ParentCreate, ParentUpdate
from schemas.transaction_schema import ChildCreate, ChildUpdate
from services.record_service import *

app=FastAPI(title="Account Transaction Api")

def database():
    db=get_connection()
    try: yield db
    finally: db.close()

@app.get("/")
def home(): return {"message":"API is running"}

@app.post("/accounts",status_code=201)
def create_parent(data:ParentCreate,db=Depends(database)):
    return insert_record(db,"accounts",['account_number', 'description', 'status'],data.model_dump())

@app.get("/accounts")
def get_parents(db=Depends(database)): return list_records(db,"accounts")

@app.get("/accounts/{record_id}/summary")
def summary_route(record_id:int,db=Depends(database)): return summary(db,record_id)

@app.get("/accounts/{record_id}")
def get_parent(record_id:int,db=Depends(database)): return parent_detail(db,record_id)

@app.put("/accounts/{record_id}")
def put_parent(record_id:int,data:ParentUpdate,db=Depends(database)):
    return update_record(db,"accounts","account_id",record_id,data.model_dump(exclude_unset=True))

@app.delete("/accounts/{record_id}")
def remove_parent(record_id:int,db=Depends(database)): return delete_parent(db,record_id)

@app.post("/transactions",status_code=201)
def create_child_route(data:ChildCreate,db=Depends(database)): return create_child(db,data.model_dump())


@app.get("/transactions/search")
def search_route(min_amount:float=Query(0,ge=0),max_amount:float=Query(999999999,ge=0),db=Depends(database)):
    return search_amount(db,min_amount,max_amount)

@app.get("/transactions/filter")
def filter_route(account_id:int,status:str="Active",db=Depends(database)):
    return filter_records(db,account_id,status)

@app.get("/transactions/top")
def top_route(limit:int=Query(3,ge=1,le=100),db=Depends(database)):
    return top_records(db,limit)


@app.get("/transactions")
def get_children(db=Depends(database)): return list_records(db,"transactions")

@app.get("/transactions/{record_id}")
def get_child_route(record_id:int,db=Depends(database)): return child_detail(db,record_id)

@app.put("/transactions/{record_id}")
def put_child(record_id:int,data:ChildUpdate,db=Depends(database)):
    return update_record(db,"transactions","transaction_id",record_id,data.model_dump(exclude_unset=True))

@app.delete("/transactions/{record_id}")
def remove_child(record_id:int,db=Depends(database)):
    return delete_record(db,"transactions","transaction_id",record_id)
