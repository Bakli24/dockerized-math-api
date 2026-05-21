from sqlalchemy import Column, Integer, String
from database import Base

class Calculation(Base):
    __tablename__ = "calculations"

    id = Column(Integer, primary_key=True, index=True)
    input1 = Column(Integer)
    input2 = Column(Integer)
    operation = Column(String)
    result = Column(String)
    status = Column(String)