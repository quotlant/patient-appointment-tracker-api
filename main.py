from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, Base, get_db

#Generate Data
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Patients Appointment Tracker",
              description = "Track Patient Appointments",
              version = "1.0")

#CREATE
@app.post("/patients/", response_model = schemas.PatientResponse)
def create_patient(patient: schemas.PatientCreate, db: Session = Depends(get_db)):
    return crud.create_patient(db, patient)

#READ ALL records
@app.get("/patients/", response_model = list[schemas.PatientResponse])
def get_patients(db: Session = Depends(get_db)):
    return crud.get_patients(db)

#READ ONE record
@app.get("/patients/{patient_id}", response_model = schemas.PatientResponse)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = crud.get_patient(db, patient_id)
    if patient is None:
        raise HTTPException(
            status_code = 404, 
            detail= "patient not Found")
    return patient

#UPDATE records
@app.put("/patients/{patient_id}", response_model = schemas.PatientResponse)
def update_patient(patient_id: int, 
                   patient: schemas.PatientUpdate, 
                   db: Session = Depends(get_db)):
    updated_patient = crud.update_patient(db, patient_id, patient)
    if updated_patient is None:
        raise HTTPException(status_code = 404,
                            detail = "patient not found")
    return updated_patient

#DELETE a record
@app.delete("/patients/{patient_id}", response_model = schemas.PatientResponse)
def delete_patient(patient_id: int, 
                   db: Session = Depends(get_db)):
    deleted_patient = crud.delete_patient(db, patient_id)
    
    if deleted_patient is None:
        raise HTTPException(status_code = 404, 
                            detail = "patient not found")
    return deleted_patient