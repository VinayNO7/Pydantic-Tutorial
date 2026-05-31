from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int 
    weight: float #kgs
    height: float #mtr
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / self.height ** 2, 2)
        return bmi



def insert_patient_data(patient1: Patient ):
    print(patient1.name)
    print(patient1.age)
    print(patient1.allergies)
    print(patient1.married)
    print('BMI', patient1.bmi)
    print("inserted into db")

patient_info = {'name' : 'vinay', 'age' : '67', 'email' : 'abc@hdfc.com', 'weight' : 56, 'height' : 1.72, 'married' : True, 'allergies' : ['pollen', 'dust'], 'contact_details' : {'phone' : '9279287102', 'emergency' : '9875107576'} }

patient1 = Patient(**patient_info)

insert_patient_data(patient1)