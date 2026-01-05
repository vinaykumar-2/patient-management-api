Patient Management API

A backend project built using FastAPI to manage patient records with CRUD operations,
validation, and computed health metrics such as BMI and health verdict.

This project demonstrates real-world API design using FastAPI and Pydantic,
including separate models for creation and update operations.

--------------------------------------------------

Features

- Create, view, update, and sort patient records
- Input validation using Pydantic models
- Computed fields: BMI and health verdict
- Partial updates using a dedicated update model
- JSON-based data storage (no database)
- Interactive Swagger UI documentation
- Proper HTTP status codes and error handling

--------------------------------------------------

Computed Health Metrics

- BMI (Body Mass Index) is calculated automatically using height and weight
- Health verdict is derived from BMI value:
  - Underweight
  - Normal
  - Obese

These values are recalculated whenever patient data is created or updated.

--------------------------------------------------

Tech Stack

- Python
- FastAPI
- Pydantic (v2)
- Uvicorn

--------------------------------------------------

Project Structure

patient-management-api/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── patients.json (local)

--------------------------------------------------

How to Run the Project

Step 1: (Optional) Create virtual environment
python -m venv venv

Step 2: Activate virtual environment

Windows:
venv\Scripts\activate

Mac / Linux:
source venv/bin/activate

Step 3: Install dependencies
pip install -r requirements.txt

Step 4: Run the server
uvicorn main:app --reload

Step 5: Open Swagger UI in browser
http://127.0.0.1:8000/docs

--------------------------------------------------

API Endpoints

GET     /                -> Welcome message
GET     /about           -> API description
GET     /view            -> View all patients
GET     /patient/{id}    -> Get patient by ID
POST    /create          -> Create a new patient
PUT     /edit/{id}       -> Update patient details
GET     /sort            -> Sort patients by height, weight, or BMI
DELETE  /delete/{id}     -> Delete a patient record

--------------------------------------------------

Notes

- patients.json is used for local storage
- Computed fields (BMI and verdict) are recalculated using Pydantic models
- Update endpoint supports partial updates using PatientUpdate model
- The project follows RESTful API design principles

--------------------------------------------------

