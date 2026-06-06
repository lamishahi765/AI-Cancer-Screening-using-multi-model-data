from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class SymptomInput(BaseModel):

    patient_name: str

    age: int

    gender: str

    smoking: str

    headache: bool

    nausea: bool

    seizures: bool

    dizziness: bool

    memory_loss: bool