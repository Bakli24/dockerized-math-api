from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models

app = FastAPI()
# Allow requests from frontend host
origins = [
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # allow all for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Base.metadata.create_all(bind=engine)

# Request schema
class CalculationRequest(BaseModel):
    input1: int
    input2: int
    operation: str

class DivideRequest(BaseModel):
    a: float
    b: float

class DivideResponse(BaseModel):
    result: float
    status: str
#----------------------------------------

@app.post("/calculate")
def calculate(data: CalculationRequest):

    db: Session = SessionLocal()
    print(data)

    try:
        if data.operation == "+":
            result = data.input1 + data.input2
        elif data.operation == "-":
            result = data.input1 - data.input2
        elif data.operation == "*":
            result = data.input1 * data.input2
        elif data.operation == "/":
            result = data.input1 / data.input2
        else:
            raise Exception("Invalid operation")

        status = "success"

    except Exception as e:
        result = None
        status = f"error: {str(e)}"
    
    print("DEBUG → inserting into DB")   

    record = models.Calculation(
        input1=data.input1,
        input2=data.input2,
        operation=data.operation,
        result=str(result),
        status=status
    )

    db.add(record)                  # step 1: prepare
    db.commit()                     # step 2: save
    print("DEBUG → commit done")
    db.close()                      # step 3: close

    return {
        "result": result,
        "status": status
    }

from fastapi import HTTPException
@app.post("/divide", response_model = DivideResponse)
def divide(data: DivideRequest):
    db: Session = SessionLocal()

    if data.b == 0:
        # if error raised
        record = models.calculation(
            input1 = data.a,
            input2 = data.b,
            operation = "/",
            result = "none",
            status = "error, division by zero"
        )
        db.add(record)                  # step 1: prepare
        db.commit()                     # step 2: save
        db.close()                      # step 3: close

        raise HTTPException(status_code = 400, answer = "cannot be divided by zero")
    
    result = data.a / data.b
    
    # if success
    record = models.calculation(
        input1 = data.a,
        input2 = data.b,
        operation = "/",
        result = str(result),
        status = "success"
    )
    db.add(record)                  # step 1: prepare
    db.commit()                     # step 2: save
    db.close()                      # step 3: close 

    return DivideResponse(
        result = result,
        status = "success"
    )