from sqlalchemy.orm import Session
import models, schemas
[]
def create_patient(db:Session, patient: schemas.PatientCreate):
    db_patient = models.Patient(**patient.model_dump())
    db.add(db_patient) #This tells SQLAlchemy: “Track this object because I want to insert it into the database.”
    db.commit() #Now SQLAlchemy actually saves it.
    db.refresh(db_patient) 
    return db_patient 

#READ ONE record
def get_patient(db: Session, patient_id: int):
    return db.query(models.Patient).filter(models.Patient.id == patient_id).first()

#READ ALL records
def get_patients(db: Session):
    return db.query(models.Patient).all()

#UPDATE a record
def update_patient(db: Session, patient_id: int, data: schemas.PatientUpdate):
    patient = db.query(models.Patient).filter(models.Patient.id == patient_id).first() 
    if not patient:
        return None
    updates = data.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(patient, field, value)
    
    db.commit()
    db.refresh(patient)
    return patient


#DELETE a record
def delete_patient(db: Session, patient_id: int):
    patient = db.query(models.Patient).filter(models.Patient.id == patient_id).first()
    if not patient:
        return None
    db.delete(patient)
    db.commit()
    return patient