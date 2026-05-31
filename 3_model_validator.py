from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model

def insert_patient_data(patient1: Patient ):
    print(patient1.name)
    print(patient1.age)
    print(patient1.allergies)
    print(patient1.married)
    print("inserted into db")

patient_info = {'name' : 'vinay', 'age' : '67', 'email' : 'abc@hdfc.com', 'weight' : 56, 'married' : True, 'allergies' : ['pollen', 'dust'], 'contact_details' : {'phone' : '9279287102', 'emergency' : '9875107576'} }

patient1 = Patient(**patient_info)

insert_patient_data(patient1)