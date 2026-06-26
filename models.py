from sqlalchemy import Column, Integer, String, Float
from database import Base

class Patient(Base):
    __tablename__ = "patients"
    
    id = Column(Integer, primary_key=True, index=True)
    
    name = Column(String, nullable=False)
    
    age = Column(Integer, nullable=False)
    
    email = Column(String, unique=True)
    
    phone = Column(String, nullable=False)
    
    doctor = Column(String, nullable=False)
    
    