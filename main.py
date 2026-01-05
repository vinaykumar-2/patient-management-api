from fastapi import FastAPI,Path,HTTPException,Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Optional,Literal
import json

app=FastAPI()

# Main Patient model (used for CREATE and RESPONSE)
class Patient(BaseModel):

    id:Annotated[str,Field(...,description='ID of the patient',examples=["P001"])]
    name:Annotated[str,Field(...,description='Patient name')]
    city:Annotated[str,Field(...,description='City where the patient is living')]
    age:Annotated[int,Field(...,gt=0,lt=120,description='Age of the patient')]
    gender:Annotated[Literal['male','female','others'],Field(...,description='Gender of the patient')]
    height:Annotated[float,Field(...,description='Height of the patient in meters')]
    weight:Annotated[float,Field(...,description='Weight of the patient in Kgs')]

    # Automatically calculated from height & weight
    @computed_field
    @property
    def bmi(self) -> float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        else:
            return 'obese'

# PatientUpdate model (used only for UPDATE)
# All fields are optional to support partial updates

class PatientUpdate(BaseModel):
    name:Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None,gt=0)]
    gender:Annotated[Optional[Literal['male','female']],Field(default=None)]
    height:Annotated[Optional[float],Field(default=None,gt=0)]
    weight:Annotated[Optional[float],Field(default=None,gt=0)]

#Load Data
def load_data():
    with open("patients.json") as f:
        data=json.load(f)
    return data

#Save Data
def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)

#Root Endpoints

@app.get("/")
def hello():
    return {"message":"A Patient Management API System"}

@app.get("/about")
def about():
    return {"message":"A fully functional API to moniter patient records"}

@app.get("/view")
def view():
    data=load_data()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str=Path(...,description="ID of the patient in DB",example="P001")):
    data=load_data()
    patient_id=patient_id.upper()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail="Patient not found")

# Sort patients based on height, weight, or BMI
@app.get("/sort")
def sort_patients(sort_by:str =Query(...,description='Sort on basics of height,weight or bmi'),order:str=Query('asc',description='Sort in asc or desc')):

    valid_fields=['height','weight','bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'Invalid field select from {valid_fields}')
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail='Invalid order select from asc,desc')
    
    data=load_data()

    sort_order= True if order =="desc" else False

    sorted_data= sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=sort_order)

    return sorted_data

@app.post('/create')
def create_patient(patient:Patient):
    data=load_data()

    #if data exists in file
    if patient.id in data:
        raise HTTPException(status_code=400,detail="patient already exist")
    
    #new patient add to database
    data[patient.id]=patient.model_dump(exclude=['id'])

    #save in to json file
    save_data(data)

    return JSONResponse(status_code=201,content={'message':'patient details added sucessfully'})

@app.put('/edit/{patient_id}')
def update_patient(patient_id:str,patient_update:PatientUpdate):

    data=load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="patient not found")
    
    # Existing patient data from JSON
    existing_patient_info=data[patient_id]

    # Extract only fields provided in request body
    updated_patient_info=patient_update.model_dump(exclude_unset=True)

    for key,value in updated_patient_info.items():
        existing_patient_info[key]=value

    #existing_patient_info -> pydantic object -> updated bmi + verdict
    existing_patient_info['id']=patient_id
    patient_paidantic_obj=Patient(**existing_patient_info)

    #-> pydantic object -> dict
    existing_patient_info=patient_paidantic_obj.model_dump(exclude='id')

    # add this dict to data
    data[patient_id]=existing_patient_info

    #save the data
    save_data(data)

    return JSONResponse(status_code=200,content={'message':'patient updated'})

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id:str):
    data=load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail="patient not found")
    
    del[data[patient_id]]

    save_data(data)

    return JSONResponse(status_code=200,content={'message':'patient deleted'})
