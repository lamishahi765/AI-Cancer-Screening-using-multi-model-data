from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime
)

from datetime import datetime

from database import Base


# =========================================
# USER TABLE
# =========================================

class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String)

    email = Column(
        String,
        unique=True,
        index=True
    )

    password = Column(String)


# =========================================
# MULTIMODAL SYMPTOM RECORDS
# =========================================

class SymptomRecord(Base):

    __tablename__ = "symptom_records"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    patient_name = Column(String)

    age = Column(Integer)

    gender = Column(String)

    smoking = Column(String)

    headache = Column(Boolean)

    nausea = Column(Boolean)

    seizures = Column(Boolean)

    dizziness = Column(Boolean)

    memory_loss = Column(Boolean)

    prediction = Column(String)

    confidence = Column(String)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )