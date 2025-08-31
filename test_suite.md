
# Healthcare Project Full API Test Suite

This file contains all cURL commands to test the application end-to-end.  
Run these in order. Delete operations are kept last so all other operations can be validated.

---

## 1. Start Services

### Start Postgres via Docker Compose
```bash
docker compose up -d
```

### Run Django locally (in venv)
```bash
source venv/bin/activate
python manage.py runserver
```

---

## 2. Authentication

### 2.1 Register User
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/   -H "Content-Type: application/json"   -d '{"email": "john@example.com", "full_name": "John Doe", "password": "StrongPass123"}'
```

### 2.2 Login (Get Tokens)
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/   -H "Content-Type: application/json"   -d '{"email": "john@example.com", "password": "StrongPass123"}'
```

Save the `access` token into a variable:
```bash
export JWT_TOKEN=<paste_access_token>
export REFRESH_TOKEN=<paste_refresh_token>
```

### 2.3 Refresh Token
```bash
curl -X POST http://127.0.0.1:8000/api/auth/refresh/   -H "Content-Type: application/json"   -d '{"refresh": "'$REFRESH_TOKEN'"}'
```

---

## 3. Doctor Service

### 3.1 Create Doctor
```bash
curl -X POST http://127.0.0.1:8000/api/doctors/   -H "Authorization: Bearer $JWT_TOKEN"   -H "Content-Type: application/json"   -d '{"name": "Dr. Alice", "specialty": "Cardiology", "phone": "1234567890", "email": "alice@hospital.com"}'
```

### 3.2 List Doctors
```bash
curl -X GET http://127.0.0.1:8000/api/doctors/ -H "Authorization: Bearer $JWT_TOKEN"
```

### 3.3 Get Doctor by ID
```bash
curl -X GET http://127.0.0.1:8000/api/doctors/1/ -H "Authorization: Bearer $JWT_TOKEN"
```

### 3.4 Update Doctor
```bash
curl -X PUT http://127.0.0.1:8000/api/doctors/1/   -H "Authorization: Bearer $JWT_TOKEN"   -H "Content-Type: application/json"   -d '{"name": "Dr. Alice Updated", "specialty": "Neurology"}'
```

---

## 4. Patient Service

### 4.1 Create Patient
```bash
curl -X POST http://127.0.0.1:8000/api/patients/   -H "Authorization: Bearer $JWT_TOKEN"   -H "Content-Type: application/json"   -d '{"name": "Bob Patient", "dob": "1990-05-01", "contact_number": "9876543210", "notes": "Diabetic"}'
```

### 4.2 List Patients
```bash
curl -X GET http://127.0.0.1:8000/api/patients/ -H "Authorization: Bearer $JWT_TOKEN"
```

### 4.3 Get Patient by ID
```bash
curl -X GET http://127.0.0.1:8000/api/patients/1/ -H "Authorization: Bearer $JWT_TOKEN"
```

### 4.4 Update Patient
```bash
curl -X PUT http://127.0.0.1:8000/api/patients/1/   -H "Authorization: Bearer $JWT_TOKEN"   -H "Content-Type: application/json"   -d '{"name": "Bob Updated", "dob": "1990-05-01", "contact_number": "1112223333", "notes": "Updated note"}'
```

---

## 5. Mapping Service

### 5.1 Assign Doctor to Patient
```bash
curl -X POST http://127.0.0.1:8000/api/mappings/   -H "Authorization: Bearer $JWT_TOKEN"   -H "Content-Type: application/json"   -d '{"patient": 1, "doctor": 1}'
```

### 5.2 List All Mappings
```bash
curl -X GET http://127.0.0.1:8000/api/mappings/ -H "Authorization: Bearer $JWT_TOKEN"
```

### 5.3 List Doctors for a Patient
```bash
curl -X GET http://127.0.0.1:8000/api/mappings/1/ -H "Authorization: Bearer $JWT_TOKEN"
```

---

## 6. Delete Operations (Run Last)

### 6.1 Delete Mapping
```bash
curl -X DELETE http://127.0.0.1:8000/api/mappings/1/ -H "Authorization: Bearer $JWT_TOKEN"
```

### 6.2 Delete Patient
```bash
curl -X DELETE http://127.0.0.1:8000/api/patients/1/ -H "Authorization: Bearer $JWT_TOKEN"
```

### 6.3 Delete Doctor
```bash
curl -X DELETE http://127.0.0.1:8000/api/doctors/1/ -H "Authorization: Bearer $JWT_TOKEN"
```

---

## 7. Validate in Database

Connect to Postgres container:
```bash
docker exec -it healthcare_db psql -U healthuser -d healthdb
```

Run SQL checks:
```sql
-- Check users
SELECT id, email FROM users_user;

-- Check doctors
SELECT id, name, specialty FROM doctors_doctor;

-- Check patients
SELECT id, name, dob FROM patients_patient;

-- Check mappings
SELECT id, patient_id, doctor_id FROM mappings_patientdoctormapping;
```

Exit DB:
```sql
\q
```
