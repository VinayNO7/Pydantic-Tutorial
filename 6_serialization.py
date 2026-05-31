from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str


class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {'city' : 'Mysore', 'state' : 'Karnataka', 'pin' : '560007'}

address1 = Address(**address_dict)

patient_dict = {'name' : 'Vinay', 'age' : 21, 'address' : address1}

patient1 = Patient(**patient_dict)

# temp = patient1.model_dump(include=['name', 'age'])
temp = patient1.model_dump(exclude=['name', 'age'])
# temp = patient1.model_dump(exclude={'address' : ['state']})
temp = patient1.model_dump(exclude_unset=True)

print(temp, type(temp))