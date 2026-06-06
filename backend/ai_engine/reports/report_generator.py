from datetime import datetime

def generate_medical_report(

    prediction,
    confidence,
    symptoms

):

    risk = (
        "HIGH"
        if confidence > 70
        else "LOW"
    )

    report = f"""
AI MEDICAL REPORT
==============================

Generated:
{datetime.now()}

--------------------------------

Prediction:
{prediction}

Confidence:
{confidence:.2f}%

Risk Level:
{risk}

--------------------------------

SYMPTOMS
--------------------------------

Headache:
{symptoms["headache"]}

Nausea:
{symptoms["nausea"]}

Seizures:
{symptoms["seizures"]}

Dizziness:
{symptoms["dizziness"]}

Memory Loss:
{symptoms["memory_loss"]}

--------------------------------

AI ANALYSIS
--------------------------------

The AI model analyzed
the MRI scan along with
patient symptoms.

The system detected
possible indicators
associated with:

{prediction}

Further clinical
evaluation is recommended.

==============================
"""

    return report