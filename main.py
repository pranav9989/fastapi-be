from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app = FastAPI()

# Database configuration
DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = (
    f"mysql+pymysql://{DB_USERNAME}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# TiDB/MySQL Engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# =========================
# HOME
# =========================

@app.get("/")
def home():
    return {"message": "Employee CRUD API Running"}

# =========================
# CREATE EMPLOYEE
# =========================

@app.post("/employees")
def create_employee(
    emp_id: int,
    emp_name: str,
    age: int,
    salary: float,
    designation: str
):
    with engine.begin() as conn:

        employee = conn.execute(
            text(
                "SELECT emp_id FROM employee WHERE emp_id = :emp_id"
            ),
            {"emp_id": emp_id}
        ).fetchone()

        if employee:
            raise HTTPException(
                status_code=400,
                detail="Employee already exists"
            )

        conn.execute(
            text("""
                INSERT INTO employee
                (
                    emp_id,
                    emp_name,
                    age,
                    salary,
                    designation
                )
                VALUES
                (
                    :emp_id,
                    :emp_name,
                    :age,
                    :salary,
                    :designation
                )
            """),
            {
                "emp_id": emp_id,
                "emp_name": emp_name,
                "age": age,
                "salary": salary,
                "designation": designation
            }
        )

    return {"message": "Employee created successfully"}

# =========================
# GET ALL EMPLOYEES
# =========================

@app.get("/employees")
def get_all_employees():

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT * FROM employee")
        )

        employees = []

        for row in result:
            employees.append(
                {
                    "emp_id": row.emp_id,
                    "emp_name": row.emp_name,
                    "age": row.age,
                    "salary": float(row.salary),
                    "designation": row.designation
                }
            )

    return employees

# =========================
# GET EMPLOYEE BY ID
# =========================

@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):

    with engine.connect() as conn:

        employee = conn.execute(
            text("""
                SELECT *
                FROM employee
                WHERE emp_id = :emp_id
            """),
            {"emp_id": emp_id}
        ).fetchone()

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return {
            "emp_id": employee.emp_id,
            "emp_name": employee.emp_name,
            "age": employee.age,
            "salary": float(employee.salary),
            "designation": employee.designation
        }

# =========================
# UPDATE EMPLOYEE
# =========================

@app.put("/employees/{emp_id}")
def update_employee(
    emp_id: int,
    emp_name: str,
    age: int,
    salary: float,
    designation: str
):

    with engine.begin() as conn:

        employee = conn.execute(
            text("""
                SELECT *
                FROM employee
                WHERE emp_id = :emp_id
            """),
            {"emp_id": emp_id}
        ).fetchone()

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        conn.execute(
            text("""
                UPDATE employee
                SET
                    emp_name = :emp_name,
                    age = :age,
                    salary = :salary,
                    designation = :designation
                WHERE emp_id = :emp_id
            """),
            {
                "emp_id": emp_id,
                "emp_name": emp_name,
                "age": age,
                "salary": salary,
                "designation": designation
            }
        )

    return {"message": "Employee updated successfully"}

# =========================
# DELETE EMPLOYEE
# =========================

@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):

    with engine.begin() as conn:

        employee = conn.execute(
            text("""
                SELECT *
                FROM employee
                WHERE emp_id = :emp_id
            """),
            {"emp_id": emp_id}
        ).fetchone()

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        conn.execute(
            text("""
                DELETE FROM employee
                WHERE emp_id = :emp_id
            """),
            {"emp_id": emp_id}
        )

    return {"message": "Employee deleted successfully"}