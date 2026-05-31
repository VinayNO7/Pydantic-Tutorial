from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        #abc@gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return value
    
    @field_validator('name')
    @classmethod
    def tranform_name(cls, value):
        return value.capitalize()

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 to 100')

def insert_patient_data(patient1: Patient ):
    print(patient1.name)
    print(patient1.age)
    print(patient1.allergies)
    print(patient1.married)
    print("inserted into db")

patient_info = {'name' : 'vinay', 'age' : '20', 'email' : 'abc@hdfc.com', 'weight' : 56, 'married' : True, 'allergies' : ['pollen', 'dust'], 'contact_details' : {'phone' : '9279287102'} }

patient1 = Patient(**patient_info)

insert_patient_data(patient1)