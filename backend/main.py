from fastapi import (
    FastAPI,
    Depends,
    UploadFile,
    File,
    HTTPException,
    Form
)

from fastapi.middleware.cors import CORSMiddleware

from fastapi.security import OAuth2PasswordBearer

from fastapi.staticfiles import StaticFiles

from sqlalchemy.orm import Session
from ai_engine.inference.lung_predict import (
    predict_lung
)

from ai_engine.explainability.lung_gradcam import (
    generate_lung_gradcam
)

from jose import JWTError, jwt

from typing import Optional

import shutil
import os
import uuid
import sys

# =========================================
# AI ENGINE PATH
# =========================================

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "."
        )
    )
)

# =========================================
# IMPORT AI MODULES
# =========================================

from ai_engine.inference.predict import (
    predict_image
)

from ai_engine.explainability.gradcam import (
    generate_gradcam
)
from ai_engine.reports.report_generator import (
    generate_medical_report
)
from schemas import SymptomInput

from models import SymptomRecord
# =========================================
# IMPORT DATABASE MODULES
# =========================================

from database import (
    SessionLocal,
    engine
)

from models import (
    Base,
    User
)

from schemas import (
    UserCreate,
    UserLogin
)

from auth import (
    hash_password,
    verify_password,
    create_access_token,
)

# =========================================
# DATABASE INITIALIZATION
# =========================================

Base.metadata.create_all(bind=engine)

# =========================================
# FASTAPI INIT
# =========================================

app = FastAPI(
    title="AI Cancer Screening API",
    version="3.0.0",
    description="""
    Multi-Modal AI-Based Early Cancer Screening System
    """
)

# =========================================
# STATIC FILES
# =========================================

UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)

app.mount(
    "/uploads",
    StaticFiles(directory=UPLOAD_DIR),
    name="uploads"
)

# =========================================
# CORS
# =========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================================
# JWT CONFIG
# =========================================

SECRET_KEY = "secret"

ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

# =========================================
# DATABASE DEPENDENCY
# =========================================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# =========================================
# ROOT API
# =========================================

@app.get("/")
def root():

    return {
        "message":
            "AI Cancer Screening API Running"
    }

# =========================================
# REGISTER API
# =========================================

@app.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    hashed_password = hash_password(
        user.password
    )

    new_user = User(
        name=user.name,
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message":
            "User registered successfully"
    }

# =========================================
# LOGIN API
# =========================================

@app.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:

        raise HTTPException(
            status_code=401,
            detail="Invalid email"
        )

    if not verify_password(
        user.password,
        existing_user.password
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    access_token = create_access_token(
        data={
            "sub": existing_user.email
        }
    )

    return {

        "access_token":
            access_token,

        "token_type":
            "bearer",

        "user": {

            "id":
                existing_user.id,

            "name":
                existing_user.name,

            "email":
                existing_user.email
        }
    }

# =========================================
# CURRENT USER
# =========================================

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    credentials_exception = HTTPException(
        status_code=401,
        detail="Invalid token"
    )

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email: Optional[str] = payload.get(
            "sub"
        )

        if email is None:

            raise credentials_exception

    except JWTError:

        raise credentials_exception

    user = db.query(User).filter(
        User.email == email
    ).first()

    if user is None:

        raise credentials_exception

    return user

# =========================================
# PROFILE API
# =========================================

@app.get("/profile")
def profile(
    current_user: User = Depends(
        get_current_user
    )
):

    return {

        "id":
            current_user.id,

        "name":
            current_user.name,

        "email":
            current_user.email
    }

# =========================================
# DASHBOARD STATS
# =========================================

@app.get("/dashboard-stats")
def dashboard_stats(
    current_user: User = Depends(
        get_current_user
    )
):

    return {

        "total_scans": 52,

        "ai_predictions": 47,

        "high_risk_cases": 12,

        "low_risk_cases": 35
    }

# =========================================
# AI PREDICTION API
# =========================================

@app.post("/predict-cancer")
async def predict_cancer(

    file: UploadFile = File(...),

    headache: Optional[bool] = Form(False),

    dizziness: Optional[bool] = Form(False),

    seizures: Optional[bool] = Form(False),

    blurred_vision: Optional[bool] = Form(False)
):

    # =====================================
    # VALIDATE IMAGE
    # =====================================

    if not file.content_type.startswith(
        "image/"
    ):

        raise HTTPException(
            status_code=400,
            detail="Invalid image"
        )

    # =====================================
    # SAVE IMAGE
    # =====================================

    unique_filename = (
        f"{uuid.uuid4()}_{file.filename}"
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_filename
    )

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    # =====================================
    # AI PREDICTION
    # =====================================

    result = predict_image(file_path)

    confidence = result["confidence"]

    # =====================================
    # MULTIMODAL SYMPTOM FUSION
    # =====================================

    symptom_score = sum([

        headache,

        dizziness,

        seizures,

        blurred_vision
    ])

    fusion_score = min(
        confidence + symptom_score * 5,
        100
    )

    # =====================================
    # AI RECOMMENDATION
    # =====================================

    if fusion_score >= 80:

        recommendation = """
        Immediate neurological consultation recommended.
        """

        risk = "High"

    elif fusion_score >= 50:

        recommendation = """
        Further MRI investigation recommended.
        """

        risk = "Medium"

    else:

        recommendation = """
        Low-risk scan detected.
        """

        risk = "Low"

    # =====================================
    # REPORT
    # =====================================

    report = f"""
    AI MEDICAL REPORT

    Prediction:
    {result["prediction"]}

    Confidence:
    {confidence}%

    Fusion Score:
    {fusion_score}%

    Risk Level:
    {risk}

    Recommendation:
    {recommendation}
    """

    return {

        "success": True,

        "prediction":
            result["prediction"],

        "confidence":
            confidence,

        "fusion_score":
            fusion_score,

        "risk":
            risk,

        "recommendation":
            recommendation,

        "report":
            report,

        "uploaded_scan":
            file_path
    }

@app.post("/predict-lung-cancer")
async def predict_lung_cancer(

    file: UploadFile = File(...),

    cough: bool = Form(False),

    chest_pain: bool = Form(False),

    smoking_history: bool = Form(False),

    weight_loss: bool = Form(False)
):

    unique_filename = (
        f"{uuid.uuid4()}_{file.filename}"
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_filename
    )

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    result = predict_lung(
        file_path
    )

    confidence = result["confidence"]

    symptom_score = sum([

        cough,

        chest_pain,

        smoking_history,

        weight_loss
    ])

    fusion_score = min(
        confidence + symptom_score * 5,
        100
    )

    if fusion_score >= 80:

        risk = "High"

    elif fusion_score >= 50:

        risk = "Medium"

    else:

        risk = "Low"

    report = f"""
    AI LUNG CANCER REPORT

    Prediction:
    {result["prediction"]}

    Confidence:
    {confidence}%

    Fusion Score:
    {fusion_score}%

    Risk:
    {risk}
    """

    return {

        "success": True,

        "prediction":
            result["prediction"],

        "confidence":
            confidence,

        "fusion_score":
            fusion_score,

        "risk":
            risk,

        "report":
            report
    }
# =========================================
# MULTIMODAL ANALYSIS
# =========================================

@app.post("/multimodal-analysis")
async def multimodal_analysis(

    # ======================================
    # PATIENT INFO
    # ======================================

    patient_name: str = Form(...),

    age: int = Form(...),

    gender: str = Form(...),

    smoking: str = Form(...),

    # ======================================
    # SYMPTOMS
    # ======================================

    headache: bool = Form(False),

    nausea: bool = Form(False),

    seizures: bool = Form(False),

    dizziness: bool = Form(False),

    memory_loss: bool = Form(False),

    # ======================================
    # FILE
    # ======================================

    file: UploadFile = File(...),

    db: Session = Depends(get_db)
):

    # ======================================
    # SAVE IMAGE
    # ======================================

    unique_filename = (
        f"{uuid.uuid4()}_{file.filename}"
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_filename
    )

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    # ======================================
    # AI PREDICTION
    # ======================================

    result = predict_image(
        file_path
    )

    prediction = result["prediction"]

    confidence = result["confidence"]

    # ======================================
    # MULTIMODAL FUSION SCORE
    # ======================================

    symptom_score = sum([

        headache,

        nausea,

        seizures,

        dizziness,

        memory_loss
    ])

    fusion_score = min(
        confidence + symptom_score * 5,
        100
    )

    # ======================================
    # RISK LEVEL
    # ======================================

    if fusion_score >= 80:

        risk = "High"

        recommendation = """
        Immediate neurological consultation recommended.
        """

    elif fusion_score >= 50:

        risk = "Medium"

        recommendation = """
        Further MRI investigation recommended.
        """

    else:

        risk = "Low"

        recommendation = """
        Low-risk scan detected.
        """

    # ======================================
    # STORE DATABASE RECORD
    # ======================================

    new_record = SymptomRecord(

        patient_name=patient_name,

        age=age,

        gender=gender,

        smoking=smoking,

        headache=headache,

        nausea=nausea,

        seizures=seizures,

        dizziness=dizziness,

        memory_loss=memory_loss,

        prediction=prediction,

        confidence=str(confidence)
    )

    db.add(new_record)

    db.commit()

    # ======================================
    # AI REPORT
    # ======================================

    report = f"""
AI MEDICAL REPORT

Patient Name:
{patient_name}

Age:
{age}

Gender:
{gender}

Smoking:
{smoking}

=================================

AI Prediction:
{prediction}

Confidence:
{confidence}%

Fusion Score:
{fusion_score}%

Risk Level:
{risk}

=================================

Symptoms:

Headache: {headache}
Nausea: {nausea}
Seizures: {seizures}
Dizziness: {dizziness}
Memory Loss: {memory_loss}

=================================

Recommendation:

{recommendation}
"""

    # ======================================
    # RESPONSE
    # ======================================

    return {

        "success": True,

        "prediction":
            prediction,

        "confidence":
            confidence,

        "fusion_score":
            fusion_score,

        "risk":
            risk,

        "recommendation":
            recommendation,

        "report":
            report
    }
# =========================================
# GENERATE GRADCAM
# =========================================

@app.post("/generate-heatmap")
async def generate_heatmap(

    file: UploadFile = File(...)
):

    unique_filename = (
        f"{uuid.uuid4()}_{file.filename}"
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_filename
    )

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    heatmap_path = generate_gradcam(
        file_path
    )

    return {

        "success": True,

        "heatmap":
            heatmap_path
    }
@app.post("/generate-lung-heatmap")
async def generate_lung_heatmap(

    file: UploadFile = File(...)
):

    unique_filename = (
        f"{uuid.uuid4()}_{file.filename}"
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_filename
    )

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    heatmap_path = generate_lung_gradcam(
        file_path
    )

    return {

        "success": True,

        "heatmap":
            heatmap_path
    }
# =========================================
# HEALTH CHECK
# =========================================

@app.get("/health")
def health_check():

    return {

        "status":
            "healthy",

        "ai_model":
            "loaded",

        "server":
            "running"
    }

