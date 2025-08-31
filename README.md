# Healthcare Management System

This project is a **monolithic Django REST Framework (DRF) application** designed for managing patients, doctors, and their mappings.  
It was built as an **assignment project** following **system design principles** and **SOLID design practices**.

---

## 🛠 Tech Stack
- **Python 3.12**
- **Django 5+**
- **Django REST Framework**
- **PostgreSQL (via Docker Compose)**
- **JWT Authentication** (djangorestframework-simplejwt)
- **Docker** (for infrastructure setup)
- **Logging** (structured JSON logs)

---

## 📌 Assumptions
- Doctors are considered **global resources** (any authenticated user can CRUD doctors).
- Patients are **owned by the user who created them**.
- Mappings (assigning doctors to patients) can only be managed by the **patient owner**.
- This ensures proper separation of concerns, while keeping the implementation simple for the assignment.

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd assignment_healthcare_project
```

### 2. Create & Activate Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file in the root folder:
```env
DJANGO_SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=postgres://healthuser:healthpass@localhost:5433/healthdb
SIMPLE_JWT_ACCESS_TOKEN_LIFETIME_MINUTES=15
SIMPLE_JWT_REFRESH_TOKEN_LIFETIME_DAYS=7
```

### 5. Start Infrastructure (Postgres via Docker Compose)
```bash
docker compose up -d
```

### 6. Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 8. Run the Server
```bash
python manage.py runserver
```

The app will be available at: **http://127.0.0.1:8000/**

---

## 🧪 Testing
- Use the included **test_suite.md** file for full API testing with `curl` commands.
- Validate data directly in Postgres:
```bash
docker exec -it healthcare_db psql -U healthuser -d healthdb
```

---

## 📖 Summary
This project demonstrates:
- Clean Django monolith structure
- Authentication & Authorization basics
- CRUD APIs for patients, doctors, mappings
- Database running in Docker

It is structured for clarity, simplicity, and maintainability as a learning project.
