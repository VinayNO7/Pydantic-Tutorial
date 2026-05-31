from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 characters', examples=['Vinay', 'Manoj'])]
    email: EmailStr
    LinkedIn_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    allergies: Annotated[Optional[List[str]], Field(default=None,max_length=10)]
    contact_details: Dict[str, str]


def insert_patient_data(patient1: Patient ):
    print(patient1.name)
    print(patient1.age)
    print(patient1.allergies)
    print(patient1.married)
    print("inserted into db")

   
patient_info = {'name' : 'vinay', 'age' : '20', 'email' : 'abc@gmail.com', 'LinkedIn_url' : 'http://linkedin.com/1322','weight' : 56, 'married' : False, 'allergies' : ['pollen', 'dust'], 'contact_details' : {'email' : 'abc@gmail.com', 'phone' : '9279287102'} }

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
