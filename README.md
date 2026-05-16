# 🎓 Student Management System — FastAPI CRUD

A RESTful API built with **FastAPI** implementing full **CRUD operations** for managing student records.

## 📋 Features

- ✅ Create a new student
- ✅ Read all students / single student by ID
- ✅ Update student information
- ✅ Delete a student
- ✅ Interactive API docs via Swagger UI

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/MuhaammadAbubakar/fastapi-crud-students.git
cd fastapi-crud-students

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
uvicorn main:app --reload
```

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| POST | `/students/` | Create a new student |
| GET | `/students/` | Get all students |
| GET | `/students/{id}` | Get student by ID |
| PUT | `/students/{id}` | Update student by ID |
| DELETE | `/students/{id}` | Delete student by ID |

## 📖 Swagger Docs

Visit: `http://127.0.0.1:8000/docs`

## 🛠️ Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic

## 👤 Author

Muhammad — Virtual University of Pakistan  
Student ID: bc240422056
