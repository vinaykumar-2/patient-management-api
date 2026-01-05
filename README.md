# 🏥 Patient Management API

A backend project built using **FastAPI** to manage patient records with full CRUD functionality, validation, and computed health metrics like **BMI** and **health verdict**.

This project demonstrates practical API design using FastAPI and Pydantic.

---

## 🚀 Features

- Create, view, update, and delete patient records
- Input validation using Pydantic models
- Computed fields: **BMI** and health verdict
- Partial updates using a separate update model
- JSON-based data storage (no database required)
- Interactive Swagger UI documentation
- Proper error handling with HTTP status codes

---

## 🧠 Computed Health Metrics

- **BMI (Body Mass Index)** is calculated automatically from height and weight
- **Health verdict** is derived from BMI:
  - Underweight
  - Normal
  - Obese

These values are recalculated whenever patient data is created or updated.

---

## 🛠 Tech Stack

- **Python**
- **FastAPI**
- **Pydantic (v2)**
- **Uvicorn**

---

## 📁 Project Structure

```
patient-management-api/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── patients.json   # local data
```

---

## ▶️ How to Run the Project

### 1️⃣ Create virtual environment (optional)
```bash
python -m venv venv
```

### 2️⃣ Activate environment

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Start the server
```bash
uvicorn main:app --reload
```

### 5️⃣ Open the interactive docs
```
http://127.0.0.1:8000/docs
```

---

## 📌 API Endpoints Overview

| Method | Endpoint             | Description                             |
|--------|----------------------|-----------------------------------------|
| GET    | `/`                 | Welcome message                         |
| GET    | `/about`            | About message                           |
| GET    | `/view`             | View all patients                       |
| GET    | `/patient/{id}`     | Get patient details by ID               |
| POST   | `/create`           | Create a new patient                    |
| PUT    | `/edit/{id}`        | Update a patient record                 |
| DELETE | `/delete/{id}`      | Delete a patient record                 |
| GET    | `/sort`             | Sort patients by height, weight, or BMI |

---

## 📝 Notes

- `patients.json` is used for local storage.
- Computed fields are recalculated using Pydantic models.
- The update endpoint uses a separate model to allow **partial updates**.
- Follows RESTful API principles.

---

