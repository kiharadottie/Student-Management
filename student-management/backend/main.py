
import os
import sqlite3

from dotenv import load_dotenv
from openai import OpenAI

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


app = FastAPI(
    title="Student Management API",
    description="Student Management System with NVIDIA AI Chatbot",
    version="1.0.0"
)

load_dotenv()

api_key = os.getenv("NVIDIA_API_KEY")
MODEL = os.getenv("NVIDIA_MODEL")

if not api_key:
    raise RuntimeError("NVIDIA_API_KEY is missing from the .env file")

if not MODEL:
    raise RuntimeError("NVIDIA_MODEL is missing from the .env file")

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=api_key,
    timeout=30.0
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db_connection():
    connection = sqlite3.connect("students.db")
    connection.row_factory = sqlite3.Row
    return connection


connection = get_db_connection()

connection.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL
    )
""")

connection.commit()
connection.close()


class Student(BaseModel):
    name: str
    age: int


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=5000)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management Backend!"
    }


@app.get("/students")
def get_students():
    connection = get_db_connection()

    students = connection.execute(
        "SELECT * FROM students"
    ).fetchall()

    connection.close()

    return [dict(student) for student in students]


@app.post("/students")
def add_student(student: Student):
    connection = get_db_connection()

    connection.execute(
        "INSERT INTO students (name, age) VALUES (?, ?)",
        (student.name, student.age)
    )

    connection.commit()
    connection.close()

    return {
        "message": "Student added successfully!"
    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    connection = get_db_connection()

    cursor = connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully!"
    }


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    connection = get_db_connection()

    cursor = connection.execute(
        "UPDATE students SET name = ?, age = ? WHERE id = ?",
        (student.name, student.age, student_id)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully!"
    }


@app.post("/chat")
def chat_with_ai(request: ChatRequest):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are a friendly, professional AI learning assistant.

                    RESPONSE GUIDELINES:

                    1. Explain concepts using beginner-friendly language.
                    2. Use descriptive Markdown headings.
                    3. Use **bold text** for important terms.
                    4. Use bullet points for lists.
                    5. Use numbered lists for instructions.
                    6. Use Markdown tables when comparing information.
                    7. Use properly formatted code blocks for programming.
                    8. Keep paragraphs short and readable.
                    9. Avoid unnecessary repetition.
                    10. Give practical examples where useful.

                    FORMATTING RULES:

                    - Return valid Markdown.
                    - Do not unnecessarily escape Markdown characters.
                    - Do not wrap the entire response in quotation marks.
                    - Do not put the entire answer inside a code block.
                    - Avoid raw Markdown escape sequences.
                    - Keep answers informative but concise.

                    Your goal is to make every answer organized,
                    readable and easy for beginners to understand.
                    """
                },
                {
                    "role": "user",
                    "content": request.message
                }
            ],
            max_tokens=1024,
            timeout=30.0
        )

        reply = response.choices[0].message.content

        if not reply:
            raise HTTPException(
                status_code=502,
                detail="The AI returned an empty response."
            )

        return {
            "reply": reply
        }

    except HTTPException:
        raise

    except Exception as e:
        print("NVIDIA API Error:", str(e))

        raise HTTPException(
            status_code=502,
            detail="The AI service could not complete your request. Please try again."
        )
