from fastapi import FastAPI
from fastapi import Path,HTTPException,Query
import json

app=FastAPI()

def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)
    return data


@app.get("/")
def hello():
    return{"message":"Patient Management System"}

@app.get("/about")
def about():
    return {"message":" Just for testing our demo patient data management system"}

@app.get("/view")
def view():
    data= load_data()
    return data

@app.get('/patient/{patient_id}')
def view(patient_id:str = Path(...,description='Write patient id',example='P003')):
         data=load_data()

         if patient_id in data:
              return data[patient_id]
         
         raise HTTPException(status_code=404,detail='Patient not found')

@app.get('/sort')
def sort_patient(sort_by:str = Query(...,description='Only sort by valid fileds'),order:str=Query('asc',description='ordered by asc and desc')):
     
     valid_fields=['height','bmi','weight']

     if sort_by not in valid_fields:
          raise HTTPException(status_code=400,detail=f'Invalid fields they are not in {valid_fields}')
     if order not in ['asc','desc']:
          raise HTTPException(status_code=400,detail='Not the valid order')
     
     data = load_data()
     data_list = list(data.values())

     sort_order=True if order=='desc' else False

     sort=sorted(data_list , key=lambda x:x.get(sort_by,0),reverse=sort_order)

     return sort