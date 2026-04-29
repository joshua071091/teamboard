# 🚀 TeamBoard – B2B Knowledge Base API Platform

## 📌 Overview

TeamBoard is a backend API platform that provides an AI-powered Knowledge Base service for companies.
Businesses can integrate this API into their products (helpdesks, chatbots, developer portals) to fetch answers to technical queries.

This project implements:

* Company registration with API key generation
* JWT-based authentication
* Knowledge Base search
* Query usage logging
* Admin usage analytics dashboard

---

## 🛠️ Tech Stack

* **Backend:** Django, Django REST Framework (DRF)
* **Authentication:** JWT (SimpleJWT)
* **Database:** PostgreSQL (Dockerized)
* **Environment կառավարation:** python-dotenv

---

## ⚙️ Project Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/joshua071091/teamboard.git
cd teamboard
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
# or
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup Environment Variables

Create a `.env` file in root:

```env
DB_NAME=teamboard
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
SECRET_KEY=your_secret_key
```

---

### 5️⃣ Run PostgreSQL via Docker

```bash
docker-compose up -d
```

---

### 6️⃣ Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 7️⃣ Create Superuser (for admin access)

```bash
python manage.py createsuperuser
```

---

### 8️⃣ Seed Knowledge Base Data

#### Option 1: Management Command

```bash
python manage.py seed_kb
```

#### Option 2: Django Shell

```bash
python manage.py shell
```

```python
from api.models import KBEntry

KBEntry.objects.create(
    question="What is JWT?",
    answer="JWT is used for authentication",
    category="general"
)
```

(Add at least 10 entries)

---

### 9️⃣ Run Server

```bash
python manage.py runserver
```

Server runs at:

```
http://127.0.0.1:8000/
```

---

## 🔑 Authentication

JWT is used for authentication.

Include token in header:

```
Authorization: Bearer <your_token>
```

---

## 📡 API Endpoints

---

### 1️⃣ Register Company

**POST** `/api/auth/register/`

#### Request

```json
{
  "username": "acmecorp",
  "password": "securepass123",
  "company_name": "Acme Corp",
  "email": "dev@acme.com"
}
```

#### Response

```json
{
  "username": "acmecorp",
  "company_name": "Acme Corp",
  "api_key": "generated_key",
  "access": "jwt_token"
}
```

---

### 2️⃣ Login

**POST** `/api/auth/login/`

#### Request

```json
{
  "username": "acmecorp",
  "password": "securepass123"
}
```

#### Response

```json
{
  "access": "jwt_token",
  "company_name": "Acme Corp",
  "api_key": "generated_key"
}
```

---

### 3️⃣ Query Knowledge Base

**POST** `/api/kb/query/` 🔒 (Protected)

#### Headers

```
Authorization: Bearer <token>
```

#### Request

```json
{
  "search": "select_related"
}
```

#### Response

```json
{
  "search": "select_related",
  "count": 2,
  "results": [
    {
      "id": 1,
      "question": "...",
      "answer": "...",
      "category": "database"
    }
  ]
}
```

---

### 4️⃣ Admin Usage Summary

**GET** `/api/admin/usage-summary/` 🔒 (Admin Only)

#### Response

```json
{
  "total_queries": 100,
  "active_companies": 5,
  "top_search_terms": [
    { "search_term": "select_related", "count": 20 }
  ]
}
```

---

## 🧱 Data Models

### Company

* Linked to Django User
* Auto-created via signal
* Stores API key and role (ADMIN / CLIENT)

### KBEntry

* Stores knowledge base Q&A
* Pre-seeded data

### QueryLog

* Tracks all search queries
* Used for analytics

---

## ⚡ Key Features

* ✅ Automatic API key generation using signals
* ✅ Secure JWT authentication
* ✅ Query logging with `transaction.atomic()`
* ✅ Admin-only analytics endpoint
* ✅ Case-insensitive keyword search using `Q` objects
* ✅ PostgreSQL with Docker

---

## 🔐 Permissions

* Register & Login → Public
* Query API → Authenticated users
* Admin API → Only users with `ADMIN` role

---

## 🧪 Testing

A Postman collection is included covering:

* Register success & failure
* Login success & failure
* Query with/without token
* Empty search validation
* Admin access control
* Query logging verification

---

## 📁 Project Structure

```
teamboard/
│── api/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── signals.py
│   ├── permissions.py
│   ├── management/commands/
│   └── urls.py
│
│── teamboard/
│   ├── settings.py
│   ├── urls.py
│
│── docker-compose.yml
│── requirements.txt
│── README.md
│── .env
```

---

## ⚠️ Important Design Decisions

### 1. Why Signals for API Key?

API keys are generated using Django signals (`post_save`) to ensure:

* Separation of concerns
* Automatic company creation
* No manual handling in views

---

### 2. Why `transaction.atomic()`?

Used in query API to ensure:

* Query execution and logging happen together
* Prevents partial writes (data inconsistency)

---

### 3. Why API Key + JWT?

* JWT → Authentication
* API Key → Client identification (for external integrations)

---

