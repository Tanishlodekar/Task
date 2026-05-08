from sqlalchemy import Column, Integer, String

from app.database.db import Base

class Document(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    aadhaar_number = Column(String)

    name = Column(String)

    dob = Column(String)

    gender = Column(String)

    address = Column(String)
